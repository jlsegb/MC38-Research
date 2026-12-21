"""Check a public snapshot or stage a reviewed update. Never execute downloads."""
import argparse
import csv
import hashlib
import io
import json
import shutil
import tempfile
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path
from verify import ROOT, require, verify

BASE = 'https://mc38.indioviejo.com/'
FILES = ('research.json citation.txt phase5.txt methods.txt runs.csv reuse.json shared.csv '
         'evidence.csv detection.csv pair_checks.csv marker_rates.csv filters.csv ledger.csv overlap.csv').split()

def download(name, source):
    if source:
        return (source/name).read_bytes()
    url = BASE+name
    with urllib.request.urlopen(url,timeout=45) as r:
        require(r.geturl()==url and r.status==200, 'unexpected URL or status for '+name)
        body = r.read(32*1024*1024+1)
        require(len(body)<=32*1024*1024,'file exceeds limit')
        return body

def pair_table(kit):
    # Derive a small presence table. Discard full target strings and source documents.
    def table(path,sep=','):
        buf = io.StringIO(kit.read('mc38/phase4/'+path).decode())
        return list(csv.DictReader(buf,delimiter=sep))
    def canon(s):
        return min(s,s.translate(str.maketrans('ACGT','TGCA'))[::-1])
    panel = table('panel.tsv','\t')
    keys = ['ref31','alt31']
    times = Counter(canon(r[k]) for r in panel for k in keys)
    a,b,n,m = 'SRR15400743','SRR15400744','ERR10322287','DRR231101'
    hits = {run:{r['id']:r for r in table('hits/'+run+'.csv')} for run in (a,b,n,m)}
    out = io.StringIO()
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow(['id',a,b])
    for r in panel:
        i = r['id']
        if not all(times[canon(r[k])]==1 for k in keys):
            continue
        if not all(hits[x][i]['ref']=='1' and hits[x][i]['alt']=='0' for x in (n,m)):
            continue
        if all('1' in (hits[x][i]['ref'],hits[x][i]['alt']) for x in (a,b)):
            writer.writerow([i,hits[a][i]['alt'],hits[b][i]['alt']])
    return out.getvalue().encode()

def comparison_table(doc):
    plan = doc['replication']
    checks = plan['checks']
    reviewed = sum(bool(c['reviewed_result']) for c in checks)
    rows = ['| Question | Anthropic reported | Our assessment |',
            '|---|---|---|']
    for c in checks:
        link = f"[{c['task']}]({BASE}activity#{c['task']})"
        evidence = f" [Result]({c['reviewed_result']})" if c['reviewed_result'] else ''
        rows.append(f"| {c['name']} {link} | **{c['reported']}** {c['context']} | **{c['verdict']}** · {c['progress']}{evidence} |")
    return [f"## Direct replication of [Claude Conjecture #290]({doc['conjecture']})",
            f"**{reviewed} of {len(checks)} comparisons reviewed** · {plan['reviewed']}",
            chr(10).join(rows),
            f"**Next scientific step** · [Check original sources (C01)]({BASE}activity#C01). "+plan['priority'],
            'A reviewed result may support, partially support or contradict a claim, or remain inconclusive. Missing original inputs leave the direct test untested. The [claim review]('+BASE+'activity#A03) considers alternative explanations separately.']

def report(doc):
    text = ['# '+doc['question'], f"**{doc['author']}** · First published {doc['published']} · [Research record]({BASE})",
            '**'+doc['status']+'.** '+doc['interpretation'], *comparison_table(doc),
            '## Related questions',
            chr(10).join('- **'+c['name']+'** '+c['progress'] for c in doc['replication']['related']),
            '## Exploratory evidence',doc['limits']]
    text+=['## Methods',
           'We compared published protein-altering variant lists and examined archived DNA and RNA data from studies of MC38 stocks. The first comparison counts distinct variants present in both lists over those in either. The separate Kerafast and Amsterdam comparison uses the union of detected alternate markers at jointly measurable sites.',
           'For the archive check, we selected markers detected in six discovery runs across two studies. Some runs were repeats. We counted exact 31-base sequence matches in assembly data. A site was observable when either the reference or alternate sequence matched. A match to both counted as alternate evidence. We restricted the RNA contrast to sites observable in all twelve runs.',
           'The [methods](data/phase5.txt), [pairwise comparison](data/methods.txt) and [accession inventory](data/runs.csv) document the filters, provenance and control selection.']
    for f in doc['findings']:
        n,d = f['numerator'],f['denominator']
        item = f"**{n:,} of {d:,} ({n/d:.2%})** · "+f['measure']+'.'
        if 'stricter_filters' in f:
            q = f['stricter_filters']
            item += f" With stricter filtering the pattern held at {q['numerator']:,} of {q['denominator']:,} sites."
        if 'source' in f:
            item += ' This reproduces the [published comparison]('+f['source']+').'
        text.extend(['## '+f['comparison'],item,f['limitation'],
                     '[Evidence table](data/'+f['data'].split('/')[-1]+') · [Cite this comparison]('+f['section']+')'])
    text+=['## Interpretation',
           'The archived DNA comparison supports a shared marker profile among some sampled stocks. The panel was chosen for agreement, and some samples are related. The RNA contrast warrants further study. A failure to detect an alternate sequence in tumor RNA cannot establish that it is absent from tumor DNA. The comparisons cannot determine how many animals contributed to the cell stocks or reconstruct vial transfers.',
           '## Sources','\n'.join('- ['+s['citation']+']('+s['url']+')' for s in doc['sources']),
           '[Research question and conjecture]('+doc['conjecture']+') · [Reproduce the checks](REPRODUCING.md)',
           'Credit **jlsegb**. [CC BY 4.0]('+doc['license']['url']+'). Link to the source and license, indicate changes and retain prior credits. [Source terms](LICENSE.md).']
    return ('\n\n'.join(text)+'\n').encode()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,help='published site public/ directory for offline comparisons')
    parser.add_argument('--refresh',action='store_true',help='write validated outputs to this working tree')
    parser.add_argument('--manifest-only',action='store_true',help='compare local evidence hashes with the published manifest')
    args=parser.parse_args()
    if args.refresh and args.manifest_only:
        parser.error('refresh requires a full check')
    if not args.refresh:
        verify()
    manifest=download('research-manifest.json',args.source)
    metadata=json.loads(manifest)
    require(metadata['source']==BASE and metadata['schema']==1,'unexpected site manifest')
    expected=metadata['sha256']
    digest,kitname=(ROOT/'replication.sha256').read_text().split()
    require(set(expected)==set(FILES+[kitname]),'review manifest file list and replication kit version')
    require(expected[kitname]==digest,'review archive pin')
    if args.manifest_only:
        require((ROOT/'data/research-manifest.json').read_bytes()==manifest,'site snapshot changed')
        for name in FILES:
            require(hashlib.sha256((ROOT/'data'/name).read_bytes()).hexdigest()==expected[name],name+' differs')
        print('Manifest matches.')
        return
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp)
        data = stage/'data'
        data.mkdir()
        (data/'research-manifest.json').write_bytes(manifest)
        for name in FILES:
            body=download(name,args.source)
            require(hashlib.sha256(body).hexdigest()==expected[name],name+' differs from the release manifest')
            (data/name).write_bytes(body)
        doc=json.loads((data/'research.json').read_text())
        require(kitname.startswith('MC38-Replication-v') and Path(kitname).name==kitname and
                doc['replication_kit']==BASE+kitname,'review kit version and update the pin')
        raw=download(kitname,args.source)
        require(hashlib.sha256(raw).hexdigest()==digest,'replication archive changed')
        with zipfile.ZipFile(io.BytesIO(raw)) as kit:
            for name in ('runs.csv','evidence.csv','detection.csv','pair_checks.csv','ledger.csv','overlap.csv','shared.csv'):
                folder='phase5/catalog/' if name=='shared.csv' else 'results/'
                require(kit.read('mc38/'+folder+name)==(data/name).read_bytes(), name+' differs from kit')
            (data/'pair_evidence.csv').write_bytes(pair_table(kit))
        for name in ('CITATION.cff','replication.sha256'):
            shutil.copyfile(ROOT/name,stage/name)
        (stage/'FINDINGS.md').write_bytes(report(doc))
        files=sorted(p.relative_to(stage) for p in stage.rglob('*') if p.is_file())
        (stage/'SHA256SUMS').write_text(''.join(hashlib.sha256((stage/p).read_bytes()).hexdigest()+'  '+p.as_posix()+'\n' for p in files))
        verify(stage)
        changes=[p for p in files+[Path('SHA256SUMS')] if not (ROOT/p).exists() or (ROOT/p).read_bytes()!=(stage/p).read_bytes()]
        if changes:
            print('Changed files:', *changes)
            if not args.refresh:
                raise SystemExit('Site and snapshot differ. Review before refreshing.')
            for p in changes:
                shutil.copyfile(stage/p,ROOT/p)
            verify()
        else:
            print('All published inputs match this snapshot.')
if __name__=='__main__':
    main()

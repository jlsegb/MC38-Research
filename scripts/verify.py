"""Recount published tables without access to the network or raw reads."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def require(condition, message):
    if not condition:
        raise ValueError(message)

def verify(root=ROOT):
    data = root / 'data'
    def rows(name):
        with (data / name).open(encoding='utf-8', newline='') as src:
            return list(csv.DictReader(src))
    def one(name, **where):
        single, = [row for row in rows(name) if all(row[k] == v for k, v in where.items())]
        return single
    def unique(records, keys):
        require(len({tuple(row[k] for k in keys) for row in records}) == len(records), 'duplicate observations')

    hashes = {line[66:]:line[:64] for line in (root/'SHA256SUMS').read_text().splitlines()}
    require(set(hashes) == {'data/'+p.name for p in data.iterdir()} | {'FINDINGS.md','CITATION.cff','replication.sha256'}, 'unlisted or missing file')
    for name, expected in hashes.items():
        require(hashlib.sha256((root/name).read_bytes()).hexdigest() == expected, 'checksum mismatch: '+name)
    doc = json.loads((data/'research.json').read_text())
    require(doc['author']=='jlsegb' and doc['license']['url']=='https://creativecommons.org/licenses/by/4.0/', 'review credit and license')
    results = {f['id']:f for f in doc['findings']}
    require(len(results)==len(doc['findings'])==4, 'review coverage for new findings')
    for f in results.values():
        require(f['suggested_citation'].startswith('jlsegb. ') and f['limitation'], 'review citation and limits')
    def check(label, observed, expected):
        require(observed == (expected['numerator'], expected['denominator']), f'{label} mismatch {observed}')
        print(f'{label}: {observed[0]:,} / {observed[1]:,} ({observed[0]/observed[1]:.2%})')

    evidence = rows('evidence.csv')
    unique(evidence, ['id'])
    shared = rows('shared.csv')
    unique(shared,['id'])
    require({r['id'] for r in shared} == {r['id'] for r in evidence}, 'panel IDs differ')
    culture = 'ERR10322281 ERR10322282 ERR10322285 ERR10322286'.split()
    tumors = 'SRR13594944 SRR13594945 SRR13594946 SRR36390739 SRR36390740 SRR36390741 SRR36390742 SRR36390743'.split()
    archive = 'ERR1422175'
    alt = {'alt','both'}
    for r in evidence:
        require(all(r[k] in {'ref','missing','alt','both'} for k in [archive]+culture+tumors), 'invalid evidence state')
        common = all(r[k]!='missing' for k in culture+tumors)
        require((r['common_RNA']=='1')==common, 'RNA observation mask')
        require((r['filtered_RNA']=='1')==(common and r['filtered']=='1'), 'strict RNA mask')
    observed = (sum(r[archive] in alt for r in evidence),sum(r[archive]!='missing' for r in evidence))
    d = one('detection.csv',run=archive,panel='catalog')
    require(observed==(int(d['alternate']),int(d['observable'])), 'archive summary')
    check('Archived DNA',observed,results['archive-dna'])
    rna = results['culture-tumor-rna']
    for panel,expected in [('common_RNA',rna),('filtered_RNA',rna['stricter_filters'])]:
        sites = [r for r in evidence if r[panel]=='1']
        matches = sum(all(r[k] in alt for k in culture) and all(r[k]=='ref' for k in tumors) for r in sites)
        check(panel,(matches,len(sites)),expected)

    pair = rows('pair_evidence.csv')
    unique(pair,['id'])
    a,b = 'SRR15400743','SRR15400744'
    pa,pb = [{r['id'] for r in pair if r[k]=='1'} for k in [a,b]]
    require(all(r[k] in {'0','1'} for k in [a,b] for r in pair),'incorrect pair state')
    score = one('pair_checks.csv',scope='clean',panel='K+L+KL',x=a,y=b)
    require([int(score[k]) for k in ('informative','x_only','y_only','shared','union')]==
            [len(pair),len(pa-pb),len(pb-pa),len(pa&pb),len(pa|pb)],'pair summary')
    check('Kerafast and AMS',(len(pa&pb),len(pa|pb)),results['kerafast-ams-dna'])

    ledger = [r for r in rows('ledger.csv') if r['subset']=='nonsyn']
    unique(ledger,['class','position','ref','alt1'])
    k,l = [{i for i,r in enumerate(ledger) if r[s+'_sheet_row']} for s in 'KL']
    pooled = one('overlap.csv',**{'class':'pooled','subset':'nonsyn'})
    require(len(k|l)==len(ledger) and [int(pooled[x]) for x in ('k_only','shared','l_only','union')]==
            [len(k-l),len(k&l),len(l-k),len(k|l)],'published variant table')
    check('Kerafast and Leiden',(len(k&l),len(k|l)),results['kerafast-leiden-lists'])

if __name__ == '__main__':
    verify()

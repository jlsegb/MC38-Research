# Reading the data

All paths below are relative to [data/](data/). The direct source of each mirrored file is its filename under [the public research site](https://mc38.indioviejo.com/). The [site manifest](data/research-manifest.json) records each file’s SHA-256 and the replication archive digest. The derived pair evidence table is created locally from that archive.

| Files | What one row represents | How to use it |
|---|---|---|
| [research.json](data/research.json), [citation.txt](data/citation.txt) | One structured report and one credit notice | Keep the comparison, denominator, limitation and source together. |
| [runs.csv](data/runs.csv), [reuse.json](data/reuse.json) | A sequencing accession and a cross-project metadata audit | A run can be a repeated measurement. Missing file fingerprints limit duplicate detection. |
| [ledger.csv](data/ledger.csv), [overlap.csv](data/overlap.csv), [filters.csv](data/filters.csv) | A published variant per subset, an overlap summary or a filter choice | Select the nonsynonymous subset once. A nonempty sheet-row value indicates list membership. |
| [shared.csv](data/shared.csv) | A marker selected for agreement in the discovery runs | Use the marker ID to join to evidence. Coordinates refer to the original mouse reference and are not interchangeable across genome builds. |
| [evidence.csv](data/evidence.csv), [detection.csv](data/detection.csv) | A marker across samples or a sample on one panel | `ref`, `alt`, `both` and `missing` denote detection states. Either allele makes a site observable. Count `both` as alternate evidence. |
| [marker_rates.csv](data/marker_rates.csv), [pair_checks.csv](data/pair_checks.csv) | A run or run pair on a specified panel and scope | The pair denominator is the union of alternate detections at jointly measurable sites. It is different from the number of observable markers. |
| [pair_evidence.csv](data/pair_evidence.csv) | One jointly informative marker from the clean broad panel | 1 indicates alternate detection, 0 indicates reference alone. SRR15400743 is AMS and SRR15400744 is Kerafast. The projection is derived from the frozen kit. |
| [methods.txt](data/methods.txt), [phase5.txt](data/phase5.txt) | Original dated methods notes | Relative paths inside these two documents refer to the full replication kit. |

## Interpretation limits

The archive sample is ERR1422175. The RNA comparison uses four culture runs from PRJEB56522, three Duke control tumors from PRJNA698537 and five Storm vehicle tumors from PRJNA1378553. Repeated sequencing, shared experimental material and marker selection limit independence. The stricter RNA mask uses the subset of filtered sites observable in all twelve runs.

List overlap, marker detection and RNA contrast use different denominators. None is a genome-wide identity estimate. The tables provide no physical vial authentication or clinical recommendations.

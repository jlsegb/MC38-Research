# MC38 cell line origins and DNA and RNA marker comparisons

**jlsegb** · First published 2026-12-17 · [Research record](https://mc38.indioviejo.com/)

## Do the mouse tumor cell stocks called MC38 share a common origin?

**Unresolved.** Several stocks share a DNA marker profile. RNA profiles differ across some studies. The data do not establish a founder count, a shared donor or a transfer history.

These exploratory comparisons use a different set of markers from Claude Conjecture 290. No raw-read alignment was performed. Marker overlap depends on the panel and which sites are observable.

## Methods

We compared published protein-altering variant lists and examined archived DNA and RNA data from studies of MC38 stocks. The first comparison counts distinct variants present in both lists over those in either. The separate Kerafast and Amsterdam comparison uses the union of detected alternate markers at jointly measurable sites.

For the archive check, we selected markers detected in six discovery runs across two studies. Some runs were repeats. We counted exact 31-base sequence matches in assembly data. A site was observable when either the reference or alternate sequence matched. A match to both counted as alternate evidence. We restricted the RNA contrast to sites observable in all twelve runs.

The [methods](data/phase5.txt), [pairwise comparison](data/methods.txt) and [accession inventory](data/runs.csv) document the filters, provenance and control selection.

## Archived MC38 sample ERR1422175 from 2017

**1,777 of 1,860 (95.54%)** · Alternate DNA matches among observable markers in the sample.

The 1,873-marker panel was selected for agreement in six separate discovery runs. A match cannot establish a common donor.

[Evidence table](data/detection.csv) · [Cite this comparison](https://mc38.indioviejo.com/#phase5)

## Four Kerafast and Leiden culture runs versus eight control tumors from Duke and Storm

**494 of 588 (84.01%)** · Sites with alternate sequence in every culture run and reference sequence alone in every tumor run among sites observable in all runs. With stricter filtering the pattern held at 418 of 473 sites.

Expression, host cells, specimen collection and sequencing effects can influence RNA detection.

[Evidence table](data/evidence.csv) · [Cite this comparison](https://mc38.indioviejo.com/#rna)

## Kerafast and AMS samples on the broad marker panel

**2,353 of 4,842 (48.60%)** · Shared alternate DNA markers among those detected in either sample at sites measurable in both.

This overlap does not measure whole-genome identity and changes with panel selection.

[Evidence table](data/pair_checks.csv) · [Cite this comparison](https://mc38.indioviejo.com/#phase4)

## Kerafast and Leiden published lists from Table S1 of Schrörs et al. (2023)

**1,829 of 5,180 (35.31%)** · Protein-altering variants present on both lists among unique variants on either list. This reproduces the [published comparison](https://doi.org/10.3389/fimmu.2023.1102282).

A variant absent from one list may have gone undetected.

[Evidence table](data/overlap.csv) · [Cite this comparison](https://mc38.indioviejo.com/#replication)

## Interpretation

The archived DNA comparison supports a shared marker profile among some sampled stocks. The panel was chosen for agreement, and some samples are related. The RNA contrast warrants further study. A failure to detect an alternate sequence in tumor RNA cannot establish that it is absent from tumor DNA. The comparisons cannot determine how many animals contributed to the cell stocks or reconstruct vial transfers.

## Sources

- [Schrörs et al. (2023)](https://doi.org/10.3389/fimmu.2023.1102282)
- [Bresser et al. (2022)](https://doi.org/10.1080/2162402X.2022.2049486)
- [Yadav et al. (2014)](https://doi.org/10.1038/nature14001)
- [Brennick et al. (2021)](https://doi.org/10.1172/JCI142823)

[Research question and conjecture](https://conjectures.claude.com/genome-gazing/290) · [Reproduce the checks](REPRODUCING.md)

Credit **jlsegb**. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Link to the source and license, indicate changes and retain prior credits. [Source terms](LICENSE.md).

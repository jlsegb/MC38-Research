# MC38 Research Record · Testing Claude Conjecture #290

## Do public MC38 samples derive from at least four unrelated tumors?

**Unresolved.** This independent review by **jlsegb** investigates [Anthropic’s Claude Conjecture #290](https://conjectures.claude.com/genome-gazing/290). Some stocks could share an ancestor while other stocks come from unrelated tumors. Four genetic groups alone would also leave the number of founding tumors open.

[Direct replication tracker](https://mc38.indioviejo.com/activity#conjecture) · [Findings and limitations](FINDINGS.md) · [Explore the evidence](https://mc38.indioviejo.com/) · [Cite this dataset](CITATION.cff)

## Direct replication

**0 of 3 comparisons reviewed** · December 21, 2026

| Anthropic’s reported evidence | Our direct test | What is missing |
|---|---|---|
| 106 of 126 studies assigned to four groups | [Grouping (C04)](https://mc38.indioviejo.com/activity#C04) · Untested | Verified assignments and exclusions, including the 20 unassigned studies |
| 1 of 666 markers shared outside Kras and Trp53 | [Ancestry (A02)](https://mc38.indioviejo.com/activity#A02) · Untested | Original marker panel and filtering rules |
| 100 of 7,442 inherited sites differed across A and B, versus 0 of 12,221 within A | [Donors (A01)](https://mc38.indioviejo.com/activity#A01) · Untested | Original sites, confirmed group labels and comparable DNA |

**Next scientific step** · [Check the original sources (C01)](https://mc38.indioviejo.com/activity#C01) and document which comparisons can be repeated exactly. The [research roadmap](https://mc38.indioviejo.com/activity#work) shows operational progress separately.

## Exploratory evidence

Several stocks share a DNA marker profile, including an archived sample from 2017. Two projects show a different pattern in tumor RNA. These comparisons use different markers and reuse some of the original projects. They cannot identify donors, count founders or authenticate vials.

[Contribute a replication, correction or dataset](CONTRIBUTING.md) · [Browse open tasks](https://mc38.indioviejo.com/contribute)

## Reproduce the exploratory results

From the repository root with Python 3.11 or newer, run

```sh
python3 scripts/verify.py
```

This offline check uses only the standard library. It verifies the snapshot hashes, recounts the archived DNA and tumor RNA results, reconstructs the two pairwise overlaps and checks the numbers against the machine-readable report.

[Reproduction guide](REPRODUCING.md) covers the full offline replay from the frozen replication kit. [Data dictionary](DATA.md) explains the evidence tables, denominators and sample identifiers. No download of raw reads is needed for either check.

## Cite and reuse

> jlsegb (2026). [*MC38 cell line origins and DNA and RNA marker comparisons*](https://mc38.indioviejo.com/). MC38 Research Record. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Credit **jlsegb**, link to the source and license, indicate changes and preserve earlier credits. See [license and source attributions](LICENSE.md) for the original studies and boundaries. The original research record was published December 17, 2026. The repository snapshot date is recorded in [CITATION.cff](CITATION.cff).

## For readers and automated systems

Start with [research.json](data/research.json) for scoped claims, denominators, limitations and a citation for each finding. The [publication process](CONTRIBUTING.md) describes how to check this snapshot against the site. The operational dashboard tracks work and benchmark results separately from the evidence.

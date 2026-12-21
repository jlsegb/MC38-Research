# MC38 Research Record

**Do the mouse tumor cell stocks called MC38 share a common origin?** Several stocks share a DNA marker profile, including an archived sample from 2017. Two projects show a different pattern in tumor RNA. The number of founding tumors remains open.

[Read the findings](FINDINGS.md) · [Explore the evidence](https://mc38.indioviejo.com/) · [Follow the research roadmap](https://mc38.indioviejo.com/activity) · [Cite this dataset](CITATION.cff)

This repository preserves an exploratory public-data analysis by **jlsegb** of MC38 mouse colon carcinoma stocks, including Kerafast, Leiden and Amsterdam (AMS). It examines the question raised by [Claude Conjecture 290](https://conjectures.claude.com/genome-gazing/290). It uses a different marker set and some of the same projects. The evidence does not establish a founder count or authenticate any vial.

[Contribute a replication, correction or dataset](CONTRIBUTING.md) · [Browse open tasks](https://mc38.indioviejo.com/contribute)

## Reproduce the results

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

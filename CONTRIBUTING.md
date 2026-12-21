# Contribute to the MC38 investigation

We welcome evidence that supports, challenges or narrows [Conjecture #290](https://conjectures.claude.com/genome-gazing/290), including negative and inconclusive results. Choose an [open task](https://mc38.indioviejo.com/contribute) or raise an independent question.

- [Report a replication](https://github.com/jlsegb/MC38-Research/issues/new?template=replication.yml) with the snapshot, inputs, method and results.
- [Suggest a correction or counterexample](https://github.com/jlsegb/MC38-Research/issues/new?template=correction.yml) with the claim and supporting evidence.
- [Suggest a public dataset](https://github.com/jlsegb/MC38-Research/issues/new?template=dataset.yml) with its accession, provenance and relevance.
- For code or documentation, open a pull request from a fork. Link the related issue and include test instructions. Keep generated research snapshots separate from proposed changes.

**GitHub issues, pull requests and attachments are public.** Share only material you have permission to publish. Attach small tables or figures directly. For large datasets, link to the original public archive or a versioned deposit. Include source credits and reuse terms.

## Private email

For private feedback or to contribute without a GitHub account, email [mc38@indioviejo.com](mailto:mc38@indioviejo.com). Include the task ID or question, your finding and links to public sources. Tell us whether we may share your findings and how you would like to be credited. Please leave out sensitive data and restricted files.

## Review and credit

New submissions are unverified. The maintainer checks provenance and independently evaluates the evidence before including it in a publication. Do not automatically run submitted code or ingest attachments. Document the decision and any remaining limitations. Link accepted public work to the issue or pull request and credit the contributor for their specific contribution using their preferred public name or handle. Respect requests to omit additional credit where licensing permits. Preserve source licenses and the original [jlsegb attribution](LICENSE.md).

## Updating the public record

The [research site](https://mc38.indioviejo.com/) is the publication source. Use one branch and one reviewed change per snapshot. Live queue counts and AI benchmark scores stay on [the dashboard](https://mc38.indioviejo.com/activity). Never copy private submissions, credentials, service files, personal data or unpublished research into this repository.

1. On the site, reconcile the evidence files, report, citation and limitations, then refresh the public manifest. When evidence changes, issue a versioned replication kit. Preserve old URLs.
2. In a clean branch, review any new kit and independently verify its digest before updating `replication.sha256`. Review the file allowlist and add checks for new claims or changed denominators. Update the version and release date in `CITATION.cff`. Keep the original publication date in the findings.
3. Run `python3 scripts/sync.py --refresh`. Before site deployment, add `--source /path/to/site/public` to use reviewed local exports. This regenerates the derived pair table, findings and checksums in a temporary directory and verifies them before copying. A changed archive or new source requires explicit review. Do not resolve a failure by accepting new hashes without review.
4. Review the diff, including attribution, method limitations and source permissions. Run `python3 scripts/verify.py`, validate the citation against CFF 1.2.0 and follow [the full replay](REPRODUCING.md) for scientific changes.
5. After site deployment run `python3 scripts/sync.py` without flags. Merge only after the live comparison passes. Check both default branches and retain their commit IDs with the release record. The daily GitHub Actions check compares the published manifest without granting write access. A failed check requires maintainer review.

### Archiving a release

For a repository DOI, first connect GitHub in [Zenodo](https://zenodo.org/account/settings/github/), sync repositories and enable this repository. After checking metadata and third-party rights, publish a GitHub release for the reviewed commit. Verify the imported authors, license, resource type and version in Zenodo before citing it. Only add a DOI after confirming what it identifies.

For a separate research report, review [FINDINGS.md](FINDINGS.md) from the chosen commit and prepare the final manuscript. Upload it as a publication using the appropriate subtype and link the dataset or archive as a related record. Do not use a dataset DOI as the article DOI. Do not imply peer review.

## Direct replication of Conjecture #290

Report each of the three comparisons separately. Use the dated assessment in data/research.json and regenerate FINDINGS.md through scripts/sync.py. Check the README count, missing inputs and links against the report. Count only reviewed direct results, including inconclusive ones. Keep AI benchmarks and operational status separate. A table replay, exploratory comparison or accepted task alone cannot change a scientific verdict.

# Reproducing this snapshot

This replay verifies the exploratory findings. The [three direct comparisons for Conjecture #290](FINDINGS.md) require separate inputs and review.

## Offline check of the exploratory numbers

Run `python3 scripts/verify.py` at the root with Python 3.11 or newer. The script checks SHA-256 digests and recounts the five ratios in [the report](FINDINGS.md), including the stricter RNA subset. It uses only the bundled tables and the standard library. A failure returns a nonzero exit code. Run `sha256sum -c SHA256SUMS` on Linux for a separate file check.

The script starts from per-marker detection states, the filtered pair table and the variant ledger. It checks the RNA observation mask against individual runs. The stricter filter uses the frozen upstream filter flag. Use the full kit to reconstruct that flag and the other upstream transformations.

## Full frozen-input replay

The exact archive is pinned in [replication.sha256](replication.sha256). From a clean checkout on Linux, download the kit and check it before extracting. Review code and dependencies before running third-party material. Use a disposable working directory without credentials. The script below assumes Python 3.11 or newer, `curl`, `unzip` and GNU checksum tools.

```sh
set -eu
kit=$(awk '{print $2}' replication.sha256)
curl --fail --show-error --location "https://mc38.indioviejo.com/$kit" --output "$kit"
sha256sum -c replication.sha256
work=$(mktemp -d)
unzip -q "$kit" -d "$work"
cd "$work/mc38"
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
sh verify.sh
```

The download and dependency installation require network access. After installation the kit checks run offline from frozen inputs. Expect `Offline checks passed`. Use a fresh extraction for a repeat run because verification reconstructs outputs. The kit contains code, frozen detection matrices, references and upstream material under their own terms. This repository keeps the relevant derived tables and checksum without republishing full third-party articles.

## Verify against the live site

Run `python3 scripts/sync.py` to compare the tables, findings and kit to the published versions without changing files. This fetches the public archive and reads selected entries as data. It never executes downloaded files. The compact pair table is regenerated using unique query pairs and both reference-only controls in the original comparison. A full source replay from external archives is a separate operation documented in the [original methods](data/phase5.txt).

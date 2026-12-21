# Candidate identity index

[Estonia: 968 indexed candidates (JSON)](data/ee.json) · [9,434 named candidacies (JSON)](https://github.com/poliitika/candidacies/blob/main/data/ee.json) · [Coverage](docs/COVERAGE.md) · [2023 checks](docs/RK2023.md).

The index covers the 2023 Riigikogu election. To read a name, look up each `candidacy_ids` entry in `candidacies` and read `ballot_name`. The 1992–2019 results are published without person links. Do not equate repeated ballot names with a single identity. Source: State Electoral Office of Estonia, [2023 final results](https://opendata.valimised.ee/api/RK_2023/RESULTS.xml). UUIDs and links were added by this project.

See the [Estonian legal assessment](docs/ESTONIA.md), [design review](docs/IMPACT.md) and [contribution rules](docs/CONTRIBUTING.md).

Each `data/<country_code>.json` maps each global UUIDv4 in `people` to its nonempty `candidacy_ids` for that country. The country describes the election, not citizenship. One person may appear in multiple country files under the same UUID. Each candidacy must point back to that person. The candidacy holds the election-time `ballot_name`, `election_id`, district, list and evidence. The index does not duplicate them. UUIDs remain linkable personal data.

## Checks

From this repository run `python3 -B -m unittest discover -s tools` with Python 3.9+ and `jsonschema` 4.18+. Tests use invented records only. The optional schema compatibility check requires a sibling `candidacies` repository.

Validate both snapshots first with the shared validator and check candidacies against the election snapshot. With the sibling checkout, run `python3 -I tools/check_links.py data/ee.json ../candidacies/data/ee.json` to check the index in both directions. The tools check consistency, not a person's identity or the lawfulness of processing.

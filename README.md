# Candidate identity index

[Estonian parliamentary elections: coverage and identity status](docs/COVERAGE.md) · [2023 index checks](docs/RK2023.md). Only tools, schemas, documentation and synthetic tests belong in this repository. No personal data or releases are distributed here. See the [Estonian legal assessment](docs/ESTONIA.md), [impact assessment and minimum fields](docs/IMPACT.md) and [contribution rules](docs/CONTRIBUTING.md). `data/` is ignored as a precaution, not a secure location.

A future `data/<country_code>.json` maps each global UUIDv4 in `people` to its nonempty `candidacy_ids` for that country. The country describes the election, not citizenship. One person may appear in multiple country files under the same UUID. Each candidacy must point back to that person. The candidacy holds the election-time `ballot_name`, `election_id`, district, list and evidence. The index does not duplicate them. UUIDs remain linkable personal data.

## Checks

From this repository run `python3 -B -m unittest discover -s tools` with Python 3.9+ and `jsonschema` 4.18+. Tests use invented records only. The optional schema compatibility check requires a sibling `candidacies` repository.

For synthetic country files, validate both snapshots first with the shared validator and check candidacies against the election snapshot. Then run `python3 -I tools/check_links.py path/to/people.json path/to/candidacies.json` to check the index in both directions. The tools check consistency, not a person's identity or the lawfulness of processing.

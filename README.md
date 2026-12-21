# Candidate identity index

[Estonia: 968 indexed candidates (JSON)](data/ee.json) · [9,434 named candidacies (JSON)](https://github.com/poliitika/candidacies/blob/main/data/ee.json) · [Coverage](docs/COVERAGE.md) · [2023 checks](docs/RK2023.md).

The index covers the 2023 Riigikogu election. Read `people[person_id].name` directly for the latest verified ballot spelling in this country snapshot. It is not necessarily the person's current legal name. The 1992–2019 results are published without person links. Do not equate repeated ballot names with a single identity. Source: State Electoral Office of Estonia, [2023 final results](https://opendata.valimised.ee/api/RK_2023/RESULTS.xml). UUIDs and links were added by this project.

See the [Estonian legal assessment](docs/ESTONIA.md), [design review](docs/IMPACT.md) and [contribution rules](docs/CONTRIBUTING.md).

Each `data/<country_code>.json` maps each global UUIDv4 in `people` to its nonempty `candidacy_ids` for that country. The country describes the election, not citizenship. One person may appear in multiple country files under the same UUID. Each candidacy must point back to that person. The candidacy holds the election, district, list and evidence. UUIDs remain linkable personal data.

## Name history

`candidacy_ids` is ordered by election date, newest first. Optional `name_history` maps earlier candidacy IDs to spellings that differ from `name`. For a given ballot, use the exact entry if present, otherwise `name`. This preserves a return to a previous spelling without inventing legal change dates. The linked candidacy supplies the source and its election supplies the date. With only one verified election per person, there is no history to report yet.

```js
function ballotName(id, row, people) {
  if (!row.person_id) return row.ballot_name;
  const person = people[row.person_id];
  return person.name_history?.[id] ?? person.name;
}
```

## Checks

From this repository run `python3 -B -m unittest discover -s tools` with Python 3.9+ and `jsonschema` 4.18+. Tests use invented records only. The optional schema compatibility check requires a sibling `candidacies` repository.

Validate both snapshots first with the shared validator and check candidacies against the election snapshot. With the sibling checkouts, run `python3 -I tools/check_links.py data/ee.json ../candidacies/data/ee.json ../elections/data/ee.json` to check the index in both directions and verify chronological order. The tools check consistency, not a person's identity or the lawfulness of processing.

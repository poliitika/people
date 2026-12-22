# Candidate identity index

[Estonia: 1,063 indexed candidates (JSON)](data/ee.json) · [9,434 named candidacies (JSON)](https://github.com/poliitika/candidacies/blob/main/data/ee.json) · [Coverage](docs/COVERAGE.md) · [2023 checks](docs/RK2023.md).

The index covers all 968 candidates in the [2023 Riigikogu election](https://opendata.valimised.ee/api/RK_2023/RESULTS.xml) and 423 earlier candidacies. Use `people[person_id].name` for display. It uses the latest verified ballot in this country snapshot, formatted for reading. It is not necessarily the person's current legal name. Do not equate repeated ballot names with a single identity. For people with multiple candidacies, `link_sources` maps each candidacy ID to [independent parliamentary evidence](docs/COVERAGE.md#cross-election-evidence). UUIDs and links were added by this project.

See the [Estonian legal assessment](docs/ESTONIA.md), [design review](docs/IMPACT.md) and [contribution rules](docs/CONTRIBUTING.md).

Each `data/<country_code>.json` maps each global UUIDv4 in `people` to its nonempty `candidacy_ids` for that country. The country describes the election, not citizenship. One person may appear in multiple country files under the same UUID. Each candidacy must point back to that person. The candidacy holds the election, district, list and evidence. UUIDs remain linkable personal data.

## Name formats

`name` is the ready-to-display full name. Use it rather than assuming a global order or separator. The optional snapshot-level `name_pattern` documents the default layout when all indicated fields exist. For RK 2023 it is `{given_name} {family_name}`. It is not executable code and never overrides an individual's `name`. The official XML separates `forename` and `surname` and uses all caps. The importer title-cases these fields for display and preserves the exact spelling as `ballot_name`. Capitalization is a formatting choice, not a verified personal preference.

Name parts are optional and may contain several words. Only populate `middle_name` if the source identifies it separately. Never split a full name on spaces. Other countries may put the family name first, use a single name or omit separators.

Optional `other_names` entries contain `type`, `name` and an evidence URL `source`. Distinguish `legal` (documented official name), `known_as` (established public usage, including a familiar short form) and `pseudonym` (a documented alias). The 2023 ballot alone does not establish any of these.

## Name history

`candidacy_ids` is ordered by election date, newest first. Optional `name_history` maps earlier candidacy IDs to spellings that differ from the latest exact ballot name (`ballot_name` or, if absent, `name`). This preserves a return to a previous spelling without inventing legal change dates. The linked candidacy supplies the source and its election supplies the date. The current histories reflect differences in capitalization. Historical records without sourced name components keep the full name only.

```js
function ballotName(id, row, people) {
  if (!row.person_id) return row.ballot_name;
  const person = people[row.person_id];
  return person.name_history?.[id] ?? person.ballot_name ?? person.name;
}
```

## Checks

From this repository run `python3 -B -m unittest discover -s tools` with Python 3.9+ and `jsonschema` 4.18+. Tests use invented records only. The optional schema compatibility check requires a sibling `candidacies` repository.

Validate both snapshots first with the shared validator and check candidacies against the election snapshot. With the sibling checkouts, run `python3 -I tools/check_links.py data/ee.json ../candidacies/data/ee.json ../elections/data/ee.json` to check the index in both directions and verify chronological order. The tools check consistency, not a person's identity or the lawfulness of processing.

## License

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository, including the selection and arrangement of data where protected. It does not restrict reuse of public-domain facts or change the terms of third-party material. See `sources` in each country file for the original sources.

We selected and reformatted data from the Estonian State Electoral Office’s [election open data](https://www.valimised.ee/et/valimiste-arhiiv/valimiste-avaandmed) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The source data remains under CC BY 4.0.

Neither license provides a legal basis for processing personal data.

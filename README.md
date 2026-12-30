# People

This index connects people to their candidacies in public elections. Include everyone who voluntarily stood for a political office chosen directly by voters, whether they won or lost. Each country record needs official evidence for that contest.

## Country files

| Country | Person IDs | Linked candidacies | Coverage |
| --- | ---: | ---: | --- |
| [Estonia](data/ee.json) | 25,235 | 29,308 | [Riigikogu 1992–2023, municipal councils 2013, 2021 and 2025, European Parliament 2004–2024](docs/COVERAGE.md) |
| [Finland](data/fi.json) | 485 | 869 | [Eduskunta winners in 1995–2023](docs/ROADMAP.md#linking-finnish-winners) |
| [Latvia](data/lv.json) | 310 | 311 | [Saeima winners in 2010–2026](docs/LATVIA.md#identity-checks) |
| [Lithuania](data/lt.json) | 300 | 300 | [Seimas winners in 1996–2024](docs/LITHUANIA.md#checking-the-winning-entries) |
| Total | 26,330 | 30,788 | 39 elections |

Coverage is partial. The [candidacy dataset](https://github.com/poliitika/candidacies) records 12,343 initial wins. Of these, **8,731 link to 5,899 people**. The other 3,612 retain their ballot names, including 731 [Finnish wins](docs/ROADMAP.md#linking-finnish-winners), 822 [Lithuanian wins](docs/LITHUANIA.md#checking-the-winning-entries), all 1,729 [Estonian council wins in 2017](docs/COVERAGE.md#municipal-councils-in-2017) and 289 [Latvian wins](docs/LATVIA.md#identity-checks). Country refers to the election and makes no citizenship claim.

**Migration from the previous repository** — On 2026-12-28 we started a new repository at the same address. Clone it afresh, discard old exports and rebuild local indexes from the current country files. Do not merge old branches into this history. Use the [matching candidacies snapshot](https://github.com/poliitika/candidacies/tree/7f3ed6263bd834c584bae37869cedbfec51ae73c) for this update. A candidate list entry identifies the contest without asserting a vote count, electoral group or mandate. See the [scope review and next steps](docs/ROADMAP.md).

## Using the index

Each key in `people` is a persistent UUIDv4. Use `name` for display. Follow verified links in the country of the election. A shared ID in another country supplies no evidence of local participation.

```js
const namesById = new Map(
  Object.entries(snapshot.people)
    .map(([id, person]) => [id, person.name])
);
```

The [JSON Schema](people.schema.json) describes all fields. Optional [biographical metadata](docs/DATES.md) carries its own evidence and uncertainty. UUIDs remain linkable personal data. See the [Estonian assessment](docs/ESTONIA.md), [design review](docs/IMPACT.md) and [Finnish, Latvian and Lithuanian sources](docs/PUBLICATION.md).

Found an error? [Open an issue](https://github.com/poliitika/people/issues/new) or [submit a pull request](https://github.com/poliitika/people/compare) with the record reference and public source. See the [correction guide](docs/CONTRIBUTING.md).

## Name formats

`name` is the ready-to-display full name. Use it rather than assuming a global order or separator. The optional snapshot-level `name_pattern` documents the default layout when all indicated fields exist. Estonia, Finland and Latvia use `{given_name} {family_name}` where both parts are available. The Finnish workbooks for 1995 and 1999 and the Lithuanian registers supply full names that we keep intact. The pattern is descriptive and never overrides an individual's `name`. The Estonian public XML reports provide separate `forename` and `surname` fields. We title-case all-capital fields for display. Linked records preserve the exact ballot spelling in `ballot_name` when needed. Capitalization is a formatting choice, not a verified personal preference.

Name parts are optional and may contain several words. Only populate `middle_name` if the source identifies it separately. Never split a full name on spaces. Other countries may put the family name first, use a single name or omit separators.

Optional `other_names` entries contain `type`, `name` and an evidence URL `source`. Distinguish `legal` (documented official name), `known_as` (established public usage, including a familiar short form) and `pseudonym` (a documented alias). Verify these separately.

## Name history

For each linked person, the latest verified ballot supplies the display name. Each [candidacy](https://github.com/poliitika/candidacies) must point back to the person. For multiple links, `link_sources` maps each candidacy ID to supporting evidence. Read these sources together. See the checks for [Estonia](docs/COVERAGE.md#cross-election-evidence) and [Finland](docs/ROADMAP.md#linking-finnish-winners).

`candidacy_ids` is ordered by election date, newest first. Optional `name_history` maps earlier candidacy IDs to spellings that differ from the latest exact ballot name (`ballot_name` or, if absent, `name`). This preserves a return to a previous spelling without inventing legal change dates. The linked candidacy supplies the source and its election supplies the date. The histories preserve capitalization and [documented surname variants](docs/COVERAGE.md#cross-election-evidence). Historical records without sourced name components keep the full name only.

```js
function ballotName(id, row, people) {
  if (!row.person_id) return row.ballot_name;
  const person = people[row.person_id];
  return person.name_history?.[id] ?? person.ballot_name ?? person.name;
}
```

## Checks

From this repository run `python3 -B -m unittest discover -s tools` with Python 3.9+ and `jsonschema` 4.18+. Tests use invented records only. The optional schema compatibility check requires a sibling `candidacies` repository.

Run `python3 -I ../.github/tools/validate.py .` with the sibling [shared checks](https://github.com/poliitika/.github) to check structure and shared IDs. The schema requires at least one candidacy per person. The link check requires both sibling snapshots and rejects unlisted or unused evidence.

Before publication, validate the snapshots for **every** country file. Check [eligibility for each contest](docs/CONTRIBUTING.md), identity and lawful processing separately.

```sh
set -e
for file in data/*.json; do
  python3 -I ../candidacies/tools/validate.py "../candidacies/$file" "../elections/$file"
  python3 -I tools/check_links.py "$file" "../candidacies/$file" "../elections/$file"
done
```

## License

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository, including the selection and arrangement of data where protected. It does not restrict reuse of public-domain facts or change the terms of third-party material. See `sources` in each country file for the original sources.

We selected and reformatted data from the Estonian State Electoral Office’s [election open data](https://www.valimised.ee/et/valimiste-arhiiv/valimiste-avaandmed) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The source data remains under CC BY 4.0.

We selected winners from the [Statistics Finland](https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use) results workbooks for 1995 and 1999 and StatFin tables for 2003 and 2007, removed result marks and expanded list labels. We reordered names where the sources gave separate fields. These tables remain under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Finland’s Ministry of Justice permits free use of its nomination and election results files. Latvia’s Central Election Commission (CVK) released the 2014, 2018 and 2022 files under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). For 2010, 2011 and 2026 we cite its electoral returns. We could not verify an open licence for the archive tables. See the [source notices](docs/PUBLICATION.md).

Source: Statistics and Research Åland (ÅSUB). We used the [re-election comparisons](docs/ROADMAP.md#earlier-finnish-links) to connect existing results. ÅSUB publishes its own material under [CC BY 4.0](https://www.asub.ax/sv/om-asub/om-asubax/anvandarvillkor-och-hanvisningar). We also cite the City of Helsinki’s election report for repeat wins.

We use the [Riigikogu open data](https://www.riigikogu.ee/avaandmed/) API for date evidence. We consolidated repeated observations and reduced precision for conflicting evidence. This material and its adaptation remain under [CC BY-SA 3.0 EE](https://creativecommons.org/licenses/by-sa/3.0/ee/). Individual records cite the supporting parliamentary tables and news reports.

We use factual statements from [Wikidata](https://www.wikidata.org/wiki/Wikidata:Licensing) under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). The [coverage report](docs/COVERAGE.md) describes the sources and transformations.

Lithuanian results cite the Central Electoral Commission (VRK). We checked both ballots and report the initial winners in our own format. This is an independent dataset. See the [Lithuanian source review](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#lithuania).

These terms do not provide a legal basis for processing personal data.

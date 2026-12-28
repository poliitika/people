# Electoral coverage

Cover people who voluntarily stood for political office in an election decided directly by the electorate, including those who lost. Apply the [same rule](CONTRIBUTING.md#who-qualifies) to each country, election and period. Work from official candidate lists and results.

## Next steps

1. **Map the election.** Verify the office, direct vote, rules for standing, dates, districts, ballot structure and published seat totals. The [election inventory](https://github.com/poliitika/elections) covers 30 elections in Estonia, 12 in Finland, 10 in Latvia and four in Lithuania. The [person index](COVERAGE.md#linked-records) currently covers parts of 13 Estonian elections.
2. **Verify who won.** Match the official initial allocation to individual results. Reconcile seats by district, electoral group and mandate type where applicable. Verify each winner's identity separately. Keep substitutes and later changes in office out of the initial result.
3. **Cover the remaining candidates.** Work through official ballots by election and district, including independents. Count each verified appearance once. Record missing results and unlinked appearances separately. An absent person link says nothing about the outcome.

### Priority contests

| Election | Initial seats | Next check |
| --- | ---: | --- |
| [Estonian Riigikogu, 1992–2023](https://github.com/poliitika/candidacies#initial-riigikogu-mandates) | 909 | All mandates verified. We reviewed the initial winners in all nine elections. Of 169 unlinked wins, [129 date from 1992–1999](COVERAGE.md#review-of-the-1992-1995-and-1999-winners) and [40 from 2003–2019](COVERAGE.md#cross-election-evidence). Resolve discrepancies against the original returns and check independent identity evidence before adding a link. |
| [European Parliament, Estonia 2024](COVERAGE.md#european-parliament-2024) | 7 | All seven initial winners are linked. Verify the 2019 allocation separately from the additional seat that took effect later. |
| [Estonian municipal councils](https://github.com/poliitika/elections/blob/main/data/ee.json) | 1,684 in 2025 and 1,717 in 2021 | Reconcile winners by council and district across 78 and 79 municipalities respectively. Ballot numbers can repeat between municipalities. Then check 2017, 2013 and earlier contests. |
| [Finnish Eduskunta, 2023](https://github.com/poliitika/elections/blob/main/docs/FI.md) | 200 | Check the final allocation in 13 constituencies. Scope ballot numbers to the constituency. Map municipal elections separately before using any municipal entries. |
| [Latvian Saeima, 2022](https://github.com/poliitika/elections/blob/main/docs/LV.md) | 100 | Verify the five constituencies and official winners. Keep preference scores separate from personal votes. |
| [Lithuanian Seimas, 2024](https://github.com/poliitika/elections/blob/main/docs/LT.md) | 141 | Reconcile 70 list seats, eight first-round wins and 63 runoff wins. Account for candidates appearing in both tiers. |

Once winners have been reviewed, return to the [remaining appearances](COVERAGE.md#linked-records). There are 7,735 unlinked parliamentary results including the 169 wins, plus 10,474 candidate list entries still to check. Keep the 1999 count discrepancy open. Extend coverage across Europe one contest at a time.

For every step, review [privacy, correction procedures and retention](IMPACT.md), rights to reuse sources and the need for each field. Preserve existing UUIDs where identity is verified. Never match by name alone. Keep unresolved links out of the index. Check [optional metadata](DATES.md) only for eligible people, births before deaths. Check both snapshots in both directions and update the [coverage table](COVERAGE.md#linked-records) with each verified batch.

## Scope review

On 2026-12-28 we reviewed all 51 country files from v0.7.1. They contained 614,290 country records for 593,692 distinct IDs, including 18,974 IDs shared between countries. Each ID appears once in the table below.

| Prior evidence | Distinct IDs | Decision for the active index |
| --- | ---: | --- |
| Reciprocal links to Estonian parliamentary results | 1,063 | Kept all 1,391 links and the original IDs from v0.1.0. |
| Estonian candidate list as the identity source | 24,071 | Verified every entry against its [official report](COVERAGE.md#sources-and-identification). Kept the IDs and linked one documented candidacy per person. |
| Finnish candidate file cited for age only | 2,512 | Removed pending verification of the exact contest, local entry and identity. |
| None of the above | 566,046 | Removed pending official electoral evidence. |

The cleanup removed **589,156 country records** and **568,558 distinct IDs** from the active dataset. This includes 3,739 Estonian records without verified candidacy evidence and all records in the other 50 country files. We removed unrelated identity references from 295 retained records and pruned unused sources. A missing record leaves participation unresolved. The review did not investigate every excluded person individually. A qualifying candidacy in one country cannot justify inclusion in another.

We verified the [candidacy links](https://github.com/poliitika/candidacies/tree/f05b935439ae9347330668ba91dac509ce53893c) against the [elections](https://github.com/poliitika/elections/blob/52debb33207cca92cf0630b5eae952fd2afe91ec/data/ee.json) and reviewed the [requirements for standing](ESTONIA.md#evidence-of-deliberate-participation). The [schema and checks](../README.md#checks) now require a reciprocal link. A URL alone cannot establish candidacy.

On 2026-12-28 we removed releases v0.2.0 through v0.7.1, their seven tags and 225 release files. We removed 11 affected revisions from the previous branch history. We then started this repository at the same address with a single initial commit containing the verified snapshot. The version numbers below refer to the previous repository. No tags or releases were carried over. Copies may remain in external clones, downloads, caches and backups. Replace old clones and regenerate any local indexes from the [current snapshot](../README.md#country-files).

### How the scope changed

Version 0.2.0 removed the mandatory candidacy link from the schema, validator and contribution rules. An identity source could replace the link. The [shared guidelines](https://github.com/poliitika/.github/commit/41f72c9ae644984ace4d5acca35b602199db5f7f) adopted the same exception. The checks then accepted records selected by public role alone, including civil servants, diplomats and judges.

| Version | Country files | Distinct IDs | Linked candidacies |
| --- | ---: | ---: | ---: |
| v0.1.0 | 1 | 1,063 | 1,391 |
| v0.2.0 | 1 | 27,904 | 1,391 |
| v0.3.0 | 4 | 50,928 | 1,391 |
| v0.4.0 | 17 | 135,654 | 1,391 |
| v0.5.0 | 22 | 250,262 | 1,391 |
| v0.6.0 | 51 | 578,234 | 1,391 |
| v0.7.0 | 51 | 593,692 | 1,391 |
| v0.7.1 | 51 | 593,692 | 1,391 |

## Country codes

Use lowercase ISO 3166-1 alpha-2 codes, including `gb` for the United Kingdom and `va` for the Holy See. For Kosovo the project uses `xk`, from the ISO 3166-1 user-assigned range XA–XZ. ISO has not assigned Kosovo an official alpha-2 code. This convention identifies a source context and makes no claim about political status.

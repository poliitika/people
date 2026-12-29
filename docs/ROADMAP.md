# Electoral coverage

Cover people who voluntarily stood for political office in an election decided directly by the electorate, including those who lost. Apply the [same rule](CONTRIBUTING.md#who-qualifies) to each country, election and period. Work from official candidate lists and results.

## Next steps

1. **Map the election.** Verify the office, direct vote, rules for standing, dates, districts, ballot structure and published seat totals. The [election inventory](https://github.com/poliitika/elections) covers 30 elections in Estonia, 16 in Finland, 11 in Latvia and eight in Lithuania. The [person index](COVERAGE.md#linked-records) currently covers parts of 17 Estonian elections.
2. **Verify who won.** Match the official initial allocation to individual results. Reconcile seats by district, electoral group and mandate type where applicable. Verify each winner's identity separately. Keep substitutes and later changes in office out of the initial result.
3. **Cover the remaining candidates.** Work through official ballots by election and district, including independents. Count each verified appearance once. Record missing results and unlinked appearances separately. An absent person link says nothing about the outcome.

### Priority contests

| Election | Initial seats | Next check |
| --- | ---: | --- |
| [Estonian Riigikogu, 1992–2023](https://github.com/poliitika/candidacies#initial-riigikogu-mandates) | 909 | All mandates verified, 874 linked. After [checking the printed dates](COVERAGE.md#checking-the-printed-date-columns), 21 wins from 1992–1999 and 14 from 2003–2019 need identity checks. Compare spelling and vote discrepancies to the original returns and seek independent electoral evidence. |
| [European Parliament, Estonia 2004–2024](COVERAGE.md#european-parliament-20042019) | 31 | All initial wins linked to 20 people. Keep the 2020 additional seat separate. The remaining 390 appearances await review. |
| [Estonian municipal councils, 2013](COVERAGE.md#municipal-councils-in-2013) | 2,951 | All 215 council allocations verified. Two wins need independent identity evidence. Keep the two-vote discrepancy separate from the verified seats. |
| [Estonian municipal councils, 2017](COVERAGE.md#municipal-councils-in-2017) | 1,729 | Verified every winning result across 79 councils and 106 districts. Seek independent evidence for all 1,729 person links. |
| [Estonian municipal councils, 2021 and 2025](COVERAGE.md#municipal-councils-in-2021-and-2025) | 3,401 | All 157 council allocations verified. One win in 2021 and three in 2025 need further identity checks. |
| [Finnish Eduskunta, 1966–2023](https://github.com/poliitika/elections/blob/main/docs/FI.md#1966-initial-winners) | 3,200 | Verified 200 initial winners in each election. Check the [two-vote gap in Kuopio in 1975](https://github.com/poliitika/elections/blob/main/docs/FI.md#1975-initial-winners) and the original ballot numbers before 2003. Review [identity evidence and reuse](#finland-in-2023) before linking elections. Map municipal contests separately. |
| [Latvian Saeima, 1993](LATVIA.md#the-1993-election) | 100 | Verified the national totals and pre-election seat allocations. Find the five constituency returns and match the original winners. |
| [Latvian Saeima, 1995–2026](LATVIA.md) | 1,000 | Verified 100 initial winners per election. Preserve multiple constituency entries within one candidacy through 2006. Review the 1995 score discrepancies. Keep the 2010 registration counts separate from the published results. |
| [Lithuanian Seimas, 1996–2024](LITHUANIA.md) | 1,122 | Verified 70 list wins per election. Four districts missed the turnout threshold in 1996 and two results were annulled in 2012. Count the two winners in 1997 and two in 2013 separately. Count a candidate on both ballots once. |

The 35 Finnish, Latvian and Lithuanian elections account for 5,422 initial mandates. We checked 5,322 winning entries in 34 elections. For Latvia in 1993 the remaining 100 seats are verified only by list at national level. The Lithuanian repeat contests in 1997–1999 and 2013 are separate. For Finland in 2023 and Latvia in 2022 we tested the reciprocal links for 300 winners in a private review. We also validated 1,100 winning candidacies from Finland (2011, 2015 and 2019) and Latvia (2010, 2011, 2014, 2018 and 2026). They remain unlinked. All 1,400 checks are within individual elections. These totals count results and can include repeat winners. This index publishes no individual records for these three countries. Check the rules on reuse and obtain independent evidence before linking appearances across elections.

Once winners have been reviewed, return to the [remaining appearances](COVERAGE.md#linked-records). In Estonia, 9,336 recorded results await a person link, including 1,770 wins. Another 17,496 appearances in these 18 elections are outside the snapshot, including 390 across the five European Parliament elections. Keep the 1999 count discrepancy open. For Finland, all [234 constituency allocations](https://github.com/poliitika/elections/blob/main/docs/FI.md#constituency-allocations-in-19661991) agree with the Ministry of Justice tables. In Latvia, check the 1993 allocation for candidates who won in several constituencies. For [Lithuania in 1992](https://github.com/poliitika/elections/blob/main/docs/LT.md#1992-source-review), check the first sitting, runoff date and certified totals before adding the election.

For every step, review [privacy, correction procedures and retention](IMPACT.md), rights to reuse sources and the need for each field. Preserve existing UUIDs where identity is verified. Never match by name alone. Keep unresolved links out of the index. Check [optional metadata](DATES.md) only for eligible people, births before deaths. Check both snapshots in both directions and update the [coverage table](COVERAGE.md#linked-records) with each verified batch.

### Finland in 2011, 2015 and 2019

The separate nomination and inspection files agreed on all 2,315 positions in [2011](https://github.com/poliitika/elections/blob/main/docs/FI.md#2011-initial-winners), 2,146 in [2015](https://github.com/poliitika/elections/blob/main/docs/FI.md#2015-initial-winners) and 2,468 in [2019](https://github.com/poliitika/elections/blob/main/docs/FI.md#2019-initial-winners). We matched both name fields, nomination order and abbreviation for all 600 winners. Preserve literal quotation marks when reading the 2015 file. These sources identify an entry in one constituency and year. A repeated spelling cannot resolve identity across elections.

### Finland in 2023

The [official reports](https://github.com/poliitika/elections/blob/main/docs/FI.md#2023-initial-winners) identify each winning candidacy by election, constituency and candidate number. The 200 winners share only 149 numbers. We checked the ballot name, votes and comparative index against the winning entry in each constituency. The separate [Ministry nomination file](https://tulospalvelu.vaalit.fi/EKV-2023/en/ehd_maa.csv) confirmed the list order number, abbreviation and both name fields for all 200 winners. The [validator](https://github.com/poliitika/candidacies#reading-the-snapshot) now checks the number range and uniqueness in that constituency.

The [Election Act, §§ 41, 122 and 124](https://www.finlex.fi/fi/lainsaadanto/1998/714), required signed agreement to stand and allowed customary or abbreviated given names on the ballot. The reports describe one contest. Matching another election requires independent evidence for that person. The earlier municipal age references cannot establish these links.

The [Ministry's open data notice](https://tulospalvelu.vaalit.fi/EKV-2023/en/ladattavat_tiedostot.html) permits free use and leaves personal data compliance to users. For public redistribution, the controller still needs to assess necessity, the applicable legal basis and any political information, retention and corrections. Check [Finland's Data Protection Act, §§ 4, 6 and 27](https://www.finlex.fi/fi/lainsaadanto/2018/1050) alongside the [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679) where applicable. Do not assume a general election index qualifies for a journalistic or research exception.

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

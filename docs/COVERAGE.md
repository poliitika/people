# Electoral coverage in Estonia

As of 2026-12-29 the [index](../data/ee.json) contains 25,235 person IDs linked to 29,308 [candidacies](https://github.com/poliitika/candidacies/blob/main/data/ee.json) in 17 direct public elections. The [scope review](ROADMAP.md#scope-review) explains the change from v0.7.1.

## Linked records

| Source | Published candidacies | Linked to a person | Still to check |
| --- | ---: | ---: | ---: |
| [2013 municipal councils](https://www.valimised.ee/sites/default/files/2023-05/KOV_2013_CANDIDATE_LIST.csv) | 14,784 | 11,925 | 2,859 |
| [2021 municipal councils](https://opendata.valimised.ee/api/KOV_2021/ELECTION_CANDIDATES.xml) | 10,025 | 6,272 | 3,753 |
| [2025 municipal councils](https://opendata.valimised.ee/api/KOV_2025/ELECTION_CANDIDATES.xml) | 9,665 | 9,240 | 425 |
| [2024 European Parliament](https://opendata.valimised.ee/api/EP_2024/ELECTION_CANDIDATES.xml) | 78 | 14 | 64 |
| Subtotal for these four elections | 34,552 | 27,451 | 7,101 |
| [2017 municipal councils](#municipal-councils-in-2017) | 11,804 | 0 | 11,804 |
| [European Parliament, 2004–2019](#european-parliament-20042019) | 350 | 24 | 326 |
| [Riigikogu returns, 1992–2023](#parliamentary-results) | 9,434 | 1,833 | 7,601 |
| Total | 56,140 | 29,308 | 26,832 |

Of the 9,021 initial mandates in the [18 elections with candidacy records](https://github.com/poliitika/candidacies), 7,251 link to 4,804 people across 17 elections. The 1,770 unlinked wins comprise 35 Riigikogu results, all 1,729 council wins from 2017 and six other council wins. All 31 European Parliament mandates have links.

The gaps count appearances. A missing link may belong to a person already covered in another election. The 7,601 unlinked Riigikogu results and 1,735 unlinked council wins retain their ballot names. The other 17,496 appearances have no local candidacy record.

## Sources and identification

On 2026-12-28 we checked the four official candidate reports against the [national totals](https://github.com/poliitika/elections/blob/main/data/ee.json) and the [rules for standing](ESTONIA.md#evidence-of-deliberate-participation). For each existing person citing one of these reports, we required exactly one row in that same report with the given name and surname matching separately ignoring case and the same complete birth date. We converted day.month.year to ISO format and checked the display name against the source fields. The original spelling is recoverable from `ballot_name` or `name`.

At the scope correction, each of the 24,071 people received one link to the cited entry. That step preserved person IDs and made no new cross-election matches. Each candidacy has a separate random UUID. Its `candidate_list_row` counts CSV data records after the header or XML `candidate` elements in document order from one. The 2013 CSV uses semicolons and a UTF-8 byte order mark. Municipal candidate numbers repeat across municipalities. Never use a candidate number or row as a person identifier.

Check the SHA-256 of the original report before relying on row positions. A revised report requires a fresh comparison.

| Report | SHA-256 on 2026-12-28 |
| --- | --- |
| `KOV_2013` | `8a6174a9072e3c756ca9f1be695e6517f6a36fc8c5b1ffa95e48d80d35bfd02d` |
| `KOV_2021` | `1d0ce84fb34cbc2e5a5c32da9c3bbd2715d2299b1f9e74a5884e4de8f793852b` |
| `KOV_2025` | `c5b9c77263acbb1b75e3d8c72a95f34cc4c30959c1b88a8518127379d4a68423` |
| `EP_2024` | `ec6a3059b6b5e2006060da90355abb36f2fe9eafcc1ab55f6b3c6a7c06527e84` |

## Municipal councils in 2013

We verified [2,951 initial mandates](https://github.com/poliitika/elections/blob/main/docs/CONTRIBUTING.md#2013-municipal-group-coverage) in 215 councils. Of these, 2,949 link to people. Together with [2021 and 2025](#municipal-councils-in-2021-and-2025), 6,346 of 6,352 municipal wins link to 4,549 distinct people.

We matched each winner in the [council reports](https://www.valimised.ee/sites/default/files/2022-02/KOV2013_election_result_data.zip) to one row of the [2013 candidate list](#sources-and-identification). The council, candidate number and ballot name had to match exactly. We compared nominations after normalizing case and whitespace. Districts come from the results. The reported votes reproduce the seats under the [rules in force](ESTONIA.md#evidence-of-deliberate-participation). The difference of two votes between the archive and statistical volume remains open.

| Evidence for the 2013 winners | Wins |
| --- | ---: |
| Existing 2013 list entry, same candidacy ID | 1,330 |
| [2021 municipal report](https://opendata.valimised.ee/api/KOV_2021/ELECTION_CANDIDATES.xml) | 431 |
| [2025 municipal report](https://opendata.valimised.ee/api/KOV_2025/ELECTION_CANDIDATES.xml) | 934 |
| [2023 parliamentary report](https://opendata.valimised.ee/api/RK_2023/ELECTION_CANDIDATES.xml) | 229 |
| [Earlier parliamentary tables](#original-parliamentary-links) | 25 |
| Unlinked | 2 |

The 1,619 new links required a unique name and full birth date in the index and 2013 report. We verified both name fields and the date in the other candidate report, then checked the existing list position or result by ballot number, district, nomination and council where applicable. For the 25 parliamentary table matches, we verified the printed name, birth date, district and votes in 2007 (one), 2011 (one), 2015 (11) and 2019 (12). We kept the two unmatched ballot names without assigning person IDs. No new people or dates were added.

## Municipal councils in 2017

The [2017 allocation](https://github.com/poliitika/elections/blob/main/docs/CONTRIBUTING.md#initial-council-mandates-in-2017) covers 79 councils and 106 districts. The [candidacy snapshot](https://github.com/poliitika/candidacies#initial-municipal-council-mandates) records 179 personal, 1,519 district and 31 compensation wins. Across all four municipal elections, 6,346 of 8,081 initial mandates link to 4,549 people.

On 29 December 2026 we checked the State Electoral Office’s [results archive](https://www.valimised.ee/sites/default/files/2022-02/KOV2017_election_result_data.zip) (SHA-256 `e09bece27774ade88e125c0c16dc754f2524aa0bdbd831301ada54b9e217e407`). For each entry, the paper and electronic counts agree with the reported total. Within each council every winning number, name, vote count and nomination matches the elected table. We checked the district and mandate type in the additional Tallinn and Tartu tables and applied the [law in force](ESTONIA.md#evidence-of-deliberate-participation) to the Tartu labels.

Neither table supplies a birth date or an independent link to another election. We left all 1,729 results without a person ID. The 10,075 other appearances are outside the snapshot.

## Municipal councils in 2021 and 2025

We verified [3,401 initial council mandates](https://github.com/poliitika/candidacies#initial-municipal-council-mandates) across all 79 councils in 2021 and 78 in 2025. Of these wins, 3,397 link to 2,452 people. The [allocation check](https://github.com/poliitika/elections/blob/main/docs/CONTRIBUTING.md#initial-council-mandates-in-2021-and-2025) includes all 174 local districts. The [law in force at each poll](ESTONIA.md#evidence-of-deliberate-participation) required deliberate participation in a direct election.

| Winning results | Already linked list entries | Other municipal report | Riigikogu 2023 report | Earlier parliamentary tables | Unlinked |
| --- | ---: | ---: | ---: | ---: | ---: |
| [2021](https://opendata.valimised.ee/api/KOV_2021/RESULTS.xml) | 285 | 1,047 | 375 | 9 | 1 |
| [2025](https://opendata.valimised.ee/api/KOV_2025/RESULTS.xml) | 1,358 | 0 | 318 | 5 | 3 |

On 2026-12-29 we matched winning results to the [candidate reports](#sources-and-identification) by council, local district, candidate number, both name fields and nomination. We checked the report hashes and row positions. For 1,643 existing entries the result replaced the list entry under the same candidacy ID. Their person links and ballot spelling stayed unchanged.

In the initial review we linked 1,752 additional wins to existing IDs. We required a unique name and full date of birth in the source report and index. For 1,047 wins in 2021 we verified the same name fields and date against the 2025 list. For 691 wins we also checked the registration number, district and list or independent status in the [2023 parliamentary report](https://opendata.valimised.ee/api/RK_2023/ELECTION_CANDIDATES.xml). For 14 wins we checked the matching row in the [2015](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIII-Riigikogu-statistikakogumik.pdf#page=52) or [2019](https://www.riigikogu.ee/wp-content/uploads/2023/12/XIV-Riigikogu-koosseis.pdf#page=53) parliamentary tables, including the name, date, group, district and votes.

The 2013 review resolved two of the six initial gaps, one in each election. All four official candidate reports for 2013, 2021, 2023 and 2025 agreed on both name fields and the full date. We checked the two results against their respective council, district, registration number, vote total, nomination and mandate type. The conflicting secondary date remains flagged. One 2021 name discrepancy and three 2025 results without a unique name and date match remain open. We assigned no new person IDs. A win does not establish subsequent service, political affiliation or membership.

## European Parliament 2004–2019

Across all five Estonian European Parliament elections, 20 people won 31 initial mandates. On 2026-12-29 we verified the [24 initial seats in 2004–2019](https://github.com/poliitika/candidacies#european-parliament-20042019) and linked them to 17 people. We checked the [rules for standing](ESTONIA.md#evidence-of-deliberate-participation) and each winner’s official candidate entry. The 2019 count excludes the additional seat that took effect on 1 February 2020.

| Official allocation | Candidate entries | Initial wins linked | Other appearances to check |
| --- | ---: | ---: | ---: |
| [2004](https://www.vvk.ee/varasemad/ep04/tulemus/mandaat_jaotus.html) | 95 | 6 | 89 |
| [2009](https://www.vvk.ee/varasemad/ep09/index.php?id=11211) | 101 | 6 | 95 |
| [2014](https://ep2014.vvk.ee/mandates.html) | 88 | 6 | 82 |
| [2019](https://ep2019.valimised.ee/et/elected-members/index.html) | 66 | 6 | 60 |

We matched each name and candidate number to the [2004 list](https://www.vvk.ee/varasemad/ep04/kandideerimine/kand_koond.html) or the 2014 and 2019 candidate pages. In [2009](https://www.vvk.ee/varasemad/ep09/index.php?id=11006) we checked the independent winner’s number and the full order of each winning closed list. We kept each exact ballot spelling. For identity comparisons we ignored case and normalized whitespace, then required an exact full date of birth and independent electoral evidence.

Fifteen people matched existing IDs. We checked eight against the 2023 Riigikogu candidate report by both name fields, date, registration number, district and list. We checked two against the 2013 municipal report and one against the 2024 European Parliament report by name fields, date and [report row](#sources-and-identification). For four more, the cited parliamentary tables confirmed the name and date on the same row as the ballot result. A repeated name in the index had only one matching date.

Two additional people account for three European Parliament wins. The official candidate entries agree with [ten Riigikogu wins](#additional-links-from-european-parliament-records) on identity. We assigned two new random person IDs and preserved all previous IDs. The individual evidence URLs are in `link_sources`.

## European Parliament 2024

Seven of the 78 candidates were already linked through the candidate report. The [official result](https://opendata.valimised.ee/api/EP_2024/RESULTS.xml) identifies seven different people as the initial winners. All 378 polling stations were confirmed, with electronic and foreign votes counted. The [seven winning results](https://github.com/poliitika/candidacies#european-parliament-2024) bring coverage to 14 appearances. The original seven list entries remain unchanged.

On 2026-12-28 we matched the results to the [2024 candidate report](https://opendata.valimised.ee/api/EP_2024/ELECTION_CANDIDATES.xml) by registration number, both name fields and electoral group. Each winner matched a unique entry in the [2023 Riigikogu candidate report](https://opendata.valimised.ee/api/RK_2023/ELECTION_CANDIDATES.xml) by given name, surname and full birth date. We verified each earlier registration number, district and list against the 2023 result and reused its person ID. The dates and ballot spellings are unchanged. No later replacements were counted.

## Parliamentary results

The parliamentary subset links 1,833 results to 1,264 people, including all [968 candidates in 2023](RK2023.md) and 865 earlier candidacies. Of these people, 618 also have a linked municipal candidacy.

All [909 initial mandates](https://github.com/poliitika/candidacies#initial-riigikogu-mandates) across nine elections have a verified result. Of these, 874 link to 458 distinct people. The remaining 35 still need identity checks. The [breakdown by election](https://github.com/poliitika/candidacies#initial-riigikogu-mandates) shows 14 gaps across the six elections since 2003 and 21 across the three earlier elections. An initial win and actual parliamentary service are separate facts.

| Official final results | Candidacies | Independent | Valid votes | Districts |
| --- | ---: | ---: | ---: | ---: |
| [1992](https://www.vvk.ee/varasemad/r92/htl_start.stm) | 628 | 25 | 458,247 | 12 |
| [1995](https://www.vvk.ee/varasemad/r95/htl_start.stm) | 1,256 | 12 | 540,699 | 11 |
| [1999](https://www.vvk.ee/varasemad/r99/htl_start.stm) | 1,884 | 19 | 484,239 | 11 |
| [2003](https://www.vvk.ee/varasemad/r03/tulemus/eesti_tulemus.html) | 963 | 16 | 494,888 | 12 |
| [2007](https://www.vvk.ee/varasemad/r07/tulemus/eesti_tulemus.html) | 975 | 7 | 550,213 | 12 |
| [2011](https://www.vvk.ee/varasemad/rk2011/election_result.html) | 789 | 32 | 575,133 | 12 |
| [2015](https://rk2015.vvk.ee/detailed.html) | 872 | 11 | 574,153 | 12 |
| [2019](https://rk2019.valimised.ee/et/voting-result/voting-result-main.html) | 1,099 | 15 | 561,141 | 12 |
| [2023](https://opendata.valimised.ee/api/RK_2023/RESULTS.xml) | 968 | 10 | 610,299 | 12 |
| Total | 9,434 | 147 | 4,849,012 | 106 |

## Birth and death dates

The [optional metadata](DATES.md) includes full dates of birth for all 25,235 IDs and 171 death dates (168 days, two months and one year). The [1992–1999 review](#new-identities-from-the-19921999-returns) supplies 68 dates, the [follow-up](#further-winners-from-1992-to-2015) supplies 18, the [printed date check](#checking-the-printed-date-columns) supplies 13 and European Parliament candidate pages supply two. The four candidate reports checked on 2026-12-28 supply 24,071 birth dates. Of those 24,071 records, 127 have death dates from Wikidata (109), the Riigikogu API (17) or an Estonian Wikipedia article (one). These sources support only the cited facts. Keep conflicting evidence flagged. Missing death dates leave vital status unknown.

### Original v0.1.0 date checks

In that release all 1,063 people had a full birth date. We matched the [State Electoral Office candidate report](https://opendata.valimised.ee/api/RK_2023/ELECTION_CANDIDATES.xml) to all 968 results from 2023 by registration number, exact ballot name, district and list or independent status. We converted `birthday` from day.month.year to ISO order. For the other 95 people we read the birth date in the same row as the previously verified parliamentary result. Each source points to the relevant PDF page. The 64 repeat candidates on the 2023 ballot also agree with the parliamentary tables.

We found 35 deaths. For 32, the [Riigikogu membership API](https://api.riigikogu.ee/v3/api-docs) supplied a death date for a unique match on full name and full date of birth. We checked terms VII–XV with `status=ALL`. The Estonian Music Information Centre disagrees on one day, so the record retains the shared year and month and flags the discrepancy. For three further matches identified via Wikidata, we verified both dates and the name in two ERR reports and one Eesti Päevaleht report. The resulting 34 full dates and one month are partial coverage. The remaining 1,028 records have no verified death date.

That enrichment left all person IDs, ballot names and candidacy links unchanged. The original matching and the [2023 results importer](RK2023.md) did not use dates of birth.

## Cross-election evidence

2,657 people have 6,730 linked appearances across multiple elections. Earlier Riigikogu results with person links total 94 in 1992, 101 in 1995, 102 in 1999, 109 in 2003, 112 in 2007, 113 in 2011, 115 in 2015 and 119 in 2019. The 383 `name_history` entries preserve the original ballot spellings.

### New identities from the 1992–1999 returns

On 29 December 2026 we linked 82 more [initial mandates](https://github.com/poliitika/candidacies#initial-riigikogu-mandates) to 68 new IDs. There were 35 in 1992, 26 in 1995 and 21 in 1999. We preserved the exact spelling from each return and all previously assigned IDs. Of the 68 people, 57 have one linked win, eight have two and three have three.

We compared the verified returns with [VII–IX Riigikogu, table 2.2, pp. 33–103](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=33). The PDF's SHA-256 was `2e294b97a1c73c9205a0799d90131cb4b095029af9d63e0030f7c532c36469bb`. The ballot name had to be unique in the election and match a single printed row after normalizing case and whitespace. We verified the year column, list, district, personal votes and mandate type using text layout and two coordinate extractions. The birth date came from the name column in that same row. We used the full name as printed on the ballot without guessing its parts.

For repeat winners, one row explicitly grouped all linked results. We checked existing ballot spellings and name histories, and held back possible variants, unresolved later wins and ambiguous rows. The new IDs do not assert that a person never appeared on another ballot. After this first pass, 19 wins in 1992, 12 in 1995 and 11 in 1999 lacked a person link.

### Further winners from 1992 to 2015

On 29 December 2026 we linked another 28 initial wins to 18 new IDs. The additions were four in 1992, three in 1995, five in 1999, seven in 2003, three in 2007, one in 2011 and five in 2015. Fourteen people account for one win each, three for three each and one for five. We preserved all previous IDs and every original ballot spelling.

We used the [same parliamentary tables](#original-parliamentary-links) and the official returns. Each printed row had to agree on the ballot name after case and whitespace normalization, the electoral group, district, personal votes and mandate type. The name and the combination of district, group and votes each located one return in that election. We checked the full birth date in the same row. Where the PDF reader joined adjacent columns in table 2.2, we extracted the name, date and each year separately from their page coordinates and checked them against the text layout and word positions.

Three sets of three wins shared a row in table 2.2. The five wins from 1999 through 2015 agreed on the full name and birth date across five volumes. Each later row also identified every earlier parliamentary term in that sequence. We preserved four earlier spellings that differ from the latest ballot in capitalization. We left uncertain spellings, conflicting records and possible matches to existing IDs for separate review.

### Checking the printed date columns

On 29 December 2026 we linked 14 more initial mandates to 13 new IDs. There were five wins in 1992, four in 1995, two in 2003, one in 2007 and two in 2015. The 1992 and 1995 results for one repeat winner share a single row in table 2.2. The other 12 people each have one verified result. All previous IDs and ballot spellings are unchanged.

We compared the [parliamentary tables](#original-parliamentary-links) with the verified returns. Each name after case and whitespace normalization and each combination of year, district, electoral group and votes had to identify a unique result. We checked the mandate type, year column and position of the name and date on the page using text layout, word coordinates and separate cell extractions. We checked existing names and name histories against the complete birth date. Namesakes with different dates stayed separate.

Nine rows print the birth and death dates together. We checked both dates in the name column, separately from the service dates. Each death followed the election. We left ambiguous readings and possible name variants unlinked.

### Additional links from European Parliament records

On 2026-12-29 we linked ten previously unlinked parliamentary wins for the two new IDs. These cover one win in 1992, two each in 1995, 1999, 2003 and 2007, and one in 2011. For each result we compared the exact name and birth date with the [independent electoral evidence](#european-parliament-20042019). We checked the electoral group, district, votes and mandate type using both text layout and column positions in [VII–IX Riigikogu, pp. 72–73](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=72), [X, p. 72](https://www.riigikogu.ee/wp-content/uploads/2014/11/X_statistikakogumik.pdf#page=72), [XI, p. 70](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIstatistikakogumik.pdf#page=70) and [XII, p. 70](https://www.riigikogu.ee/wp-content/uploads/2014/11/Riigikogu-XII-koosseis.-Statistikat-ja-levaated.pdf#page=70). A separate 1999 result remains unlinked because the name in the table differs from the ballot.

The dated reviews below give counts at the time of each check. See the [current totals](#parliamentary-results) for the remaining gaps.

### Review of the 2019 winners

On 2026-12-28 we checked the 41 [initial winners](https://rk2019.valimised.ee/et/election-result/acquired-mandates.html) who lacked a person link. We verified each electoral row against [XIV Riigikogu, table 1.3.2, pp. 53–78](https://www.riigikogu.ee/wp-content/uploads/2023/12/XIV-Riigikogu-koosseis.pdf#page=53) by ballot name, district, personal votes and mandate type. We checked the coordinates of the printed columns as well as the text, including wrapped surnames. For one earlier ballot spelling the table explicitly gives both surname forms. The data makes no claim about when a name changed.

For 39 winners the same row supplied a full birth date and a name that uniquely matched an existing person and a later official candidate entry. We checked the name parts, exact date and election-specific evidence in the [2023 parliamentary report](https://opendata.valimised.ee/api/RK_2023/ELECTION_CANDIDATES.xml) for 35, the [2021 municipal report](https://opendata.valimised.ee/api/KOV_2021/ELECTION_CANDIDATES.xml) for one and the [2025 municipal report](https://opendata.valimised.ee/api/KOV_2025/ELECTION_CANDIDATES.xml) for three. We verified 2023 registration numbers, districts and ballot groups and rechecked municipal report hashes and row positions. For a municipal entry the parliamentary table supplies independent evidence for the match to that entry. We preserved all existing IDs and left two links open, one with an unresolved name flag and one without a confirmed match in the index.

### Review of the 2015 winners

On 2026-12-28 we reviewed the 47 [initial winners](https://rk2015.vvk.ee/acquired-mandates.html) who lacked a person link. We compared the name, electoral group, district, personal votes and mandate type with [XIII Riigikogu, table 1.3.2, pp. 52–76](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIII-Riigikogu-statistikakogumik.pdf#page=52). For each new link, both the printed column positions and the text layout placed the full birth date in the same row as the winning result.

For 38 winners the ballot name and full date matched a single existing ID. We also verified the given name, surname and date in a separate official candidate report. The [2023 parliamentary report](https://opendata.valimised.ee/api/RK_2023/ELECTION_CANDIDATES.xml) confirmed 26 matches, including the registration number, district and list for that election. We rechecked the [municipal report hashes and row positions](#sources-and-identification) for six matches in 2013, two in 2021 and four in 2025. The parliamentary table supplies independent evidence for the municipal links. We left nine results unlinked. Two parliamentary rows use a longer surname than the ballot and seven other rows lack an exact name and birth date match in the index.

### Review of the 2011 winners

On 2026-12-28 we reviewed the 52 [initial winners](https://www.vvk.ee/varasemad/rk2011/mandate_acquisition.html) who lacked a person link. For 47 winners the name, electoral group, district, personal votes and mandate type agreed with [XII Riigikogu, table 1.3.2, pp. 58–79](https://www.riigikogu.ee/wp-content/uploads/2014/11/Riigikogu-XII-koosseis.-Statistikat-ja-levaated.pdf#page=58). We checked both the column positions and the text layout. Each name and full birth date matched one existing ID and a unique entry in another candidate report.

We verified the name fields, date, registration number, district and list in the [2023 parliamentary report](https://opendata.valimised.ee/api/RK_2023/ELECTION_CANDIDATES.xml) for 26 winners. For 12 matches in 2013, four in 2021 and five in 2025 we checked the [municipal report hashes and row positions](#sources-and-identification) and verified both name fields and the date. We preserved all 47 earlier ballot spellings. Three name discrepancies and two rows without a verified match remain open.

### Review of the 2007 and 2003 winners

On 2026-12-28 we checked the 60 unlinked [2007 winners](https://www.vvk.ee/varasemad/r07/tulemus/mandaat_omand.html) and 67 unlinked [2003 winners](https://www.vvk.ee/varasemad/r03/tulemus/mandaat_omand.html). We checked the ballot name, electoral group, district, personal votes and mandate type in table 1.3.2 of the [XI Riigikogu volume, pp. 62–78](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIstatistikakogumik.pdf#page=62) and the [X Riigikogu volume, pp. 60–84](https://www.riigikogu.ee/wp-content/uploads/2014/11/X_statistikakogumik.pdf#page=60). We checked both the column positions and the text layout to read each full birth date from the same row.

For 102 wins the name and date matched one existing ID and a unique entry in another candidate report. We verified both name fields and the date, plus the registration number, district and list in [2023](https://opendata.valimised.ee/api/RK_2023/ELECTION_CANDIDATES.xml) or the [report hash and row position](#sources-and-identification) for a municipal election.

| Election | Municipal 2013 | Municipal 2021 | Municipal 2025 | Riigikogu 2023 | Parliamentary tables only | Still open |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2007 | 12 | 5 | 8 | 25 | 1 | 9 |
| 2003 | 18 | 7 | 11 | 16 | 0 | 15 |

One additional 2007 row explicitly lists both surname forms. The later spelling and full date agree with the verified 2011 and 2015 results in the corresponding parliamentary tables. We preserved the original ballot spelling for each election. In 2003 one surname discrepancy remains unresolved. The other 23 open results lack an exact name and birth date match in the existing index.

### Review of the 1992, 1995 and 1999 winners

On 2026-12-28 we reviewed the 210 initial wins still missing a person link in the three earliest elections. In [VII–IX Riigikogu, table 2.2, pp. 33–103](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=33) a single row can cover several elections. We checked the position of each year column and compared the electoral group, district, personal votes and mandate type to the official result. We checked the ballot name and full birth date in the same row against both the column positions and the text layout.

We confirmed 81 wins for 60 existing IDs. Each name and date matched a single ID and a unique candidate entry in a separate election. We rechecked both name fields and the date, plus the [municipal report hash and row position](#sources-and-identification) or the registration number, district and list in [2023](https://opendata.valimised.ee/api/RK_2023/ELECTION_CANDIDATES.xml).

| Official allocation | Municipal 2013 | Municipal 2021 | Municipal 2025 | Riigikogu 2023 | Wins linked in this review | Still open |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [1992](https://www.vvk.ee/varasemad/r92/vtl_viis.stm) | 6 | 3 | 7 | 4 | 20 | 55 |
| [1995](https://www.vvk.ee/varasemad/r95/vtl_viis.stm) | 13 | 7 | 1 | 7 | 28 | 40 |
| [1999](https://www.vvk.ee/varasemad/r99/vtl_viis.stm) | 9 | 5 | 7 | 12 | 33 | 34 |

Among the 129 open wins, 117 rows had no unique match in the existing index and one had an unresolved flag. Eleven results need further comparison with the parliamentary table, including ballot spellings and vote totals. The [official allocations](https://github.com/poliitika/candidacies#initial-riigikogu-mandates) remain unchanged. A missing match does not establish that the person is absent from the index.

### Original parliamentary links

In v0.1.0, 159 people had 487 linked election results. We reused 64 existing 2023 UUIDs and assigned 95 new random UUIDs for documented historical groups.

To audit a link, follow `link_sources` by candidacy ID and compare the official election result cited in the candidacy. Each endpoint must match a unique ballot name within that year (ignoring case and normalizing whitespace), district and exact personal vote count. These checks identify the **result**. They do not by themselves identify a person across elections. The additional evidence is:

- [VII–IX Riigikogu, table 2.2](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=33): a single row groups results across terms. Match each district/vote pair to exactly one return in 1992, 1995 or 1999, in order. Never assume a blank term means zero votes.
- [X](https://www.riigikogu.ee/wp-content/uploads/2014/11/X_statistikakogumik.pdf#page=60), [XI](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIstatistikakogumik.pdf#page=62), [XII](https://www.riigikogu.ee/wp-content/uploads/2014/11/Riigikogu-XII-koosseis.-Statistikat-ja-levaated.pdf#page=58), [XIII](https://www.riigikogu.ee/wp-content/uploads/2014/11/XIII-Riigikogu-statistikakogumik.pdf#page=52) and [XIV](https://www.riigikogu.ee/wp-content/uploads/2023/12/XIV-Riigikogu-koosseis.pdf#page=53) Riigikogu, table 1.3.2, and [XV Riigikogu](https://www.riigikogu.ee/riigikogu/koosseis/muudatused-koosseisus/): the later row explicitly lists earlier terms served. Check the same name against the earlier term's own electoral row. Require consistent prior-term references between every pair in the group. A replacement member may have stood without winning an initial seat. We do not infer a mandate from inclusion here.

A second pass recovered 122 earlier candidacies in 34 groups. The PDF text stream sometimes joins the final column to the preceding cell. We checked the rendered row and the coordinates of the name, district, vote and prior-term fields separately, including the three distinct year columns in table 2.2. We did not carry over a term number from an adjacent row.

A third pass linked 25 earlier results in nine groups. A second PDF reader checked individual character positions where the first reader grouped text across columns or inserted spaces within names. The printed name, district, vote count and earlier terms had to agree with the electoral evidence. No approximate name matches were accepted.

The review excluded ambiguous names, inconsistent histories, and groups with a later same-name ballot but no corroborating parliamentary result for it. It did not use birth details, contact information or national IDs. Links are limited to candidates documented in these tables; missing links do not establish that somebody ran only once. The sample overrepresents people who served. Combining results increases the consequences of misidentification: do not infer current affiliation or membership, and suspend disputed links for private review.

## How partial are the links?

For successive election pairs, intersect the sets of linked `person_id` values in the two elections, excluding missing IDs. Compare these with the research totals in [Eesti Vabariigi teaduspreemiad 2008, table 1, PDF p. 141](https://www.akadeemia.ee/wp-content/uploads/2020/05/tp_2008.pdf#page=141):

| Elections | Linked in this snapshot | Published repeat candidates |
| --- | ---: | ---: |
| 1992 → 1995 | 48 | 274 |
| 1995 → 1999 | 44 | 419 |
| 1999 → 2003 | 41 | 403 |
| 2003 → 2007 | 58 | 371 |

These are pair counts, not distinct people across all years. The study does not identify which ballots belong to the same person. Its aggregate totals are a coverage comparison, not evidence for individual links or an exact count of missing records.

## Archive discrepancies

Of the 9,435 candidacies in the national summaries, 9,434 are accounted for. The [statistical volume](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf) and the detailed returns differ in two elections:

- **1992:** the 25 independents listed on p. 38 all match results. One additional district 12 row is absent from that table and is excluded pending clarification. Zero votes alone are not a reason to exclude a candidacy.
- **1999:** the district results give 166 for Eesti Maarahva Erakond, against 167 on p. 50. The 1,884 observed results agree with [parliamentary table 1.1](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=9). No extra record was inferred.

For each Riigikogu election, ballot numbers are unique and votes reconcile for every group in every district, including independents and zero votes. Count each result once, excluding subtotals, duplicate mobile tables and overlapping national lists. The sibling `candidacies/tools/archive_ee.py` records the district source for each historical result. No party membership is inferred.

Keep the review files outside Git. See the [electoral scope](ESTONIA.md) and [outstanding decisions](IMPACT.md) on retention, rights and disclosure.

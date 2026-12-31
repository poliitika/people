# Latvia’s election winners

## The 1993 election

The [national return](https://github.com/poliitika/elections/blob/main/docs/LV.md#5th-saeima-1993) assigns 100 seats to eight of the 23 lists. The election law required written consent and allowed the same candidate to stand in several constituencies under one list name. The [19 June 1993 returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-5-and-6-june-1993) identify 100 elected entries by list and give all 115 constituency vote and seat counts. We reproduced the allocation across the five constituencies and confirmed all 23 list numbers against the [official draw](https://www.vestnesis.lv/ta/id/235797). The elected table does not specify which district each winner represented. Check the original ballots, personal scores and decisions resolving multiple wins. Residence cannot establish where someone won.

## The 1995 election

The [CVK decision and returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-30-september-and-1-october-1995) account for all 100 seats. The constituency tables have 1,765 entries for 1,007 candidates. One winner in Latgale requires the decision to resolve the archive marker. Check the irregular scores and positions before using these tables for individual records.

## The 1998 election

The [CVK returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-3-october-1998-election) show 1,958 entries for 1,081 candidates. Each of the 100 elected entries matches the official decision by list, constituency and ballot spelling. A candidate winning in multiple constituencies kept one seat. The tables lack a common candidate reference across constituencies. Keep distinct counts by list open.

## The 2002 and 2006 elections

The [2002 returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-5-october-2002-election) show 1,897 constituency entries for 1,019 people. The [2006 returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-7-october-2006-election) show 1,954 entries for 1,024 people. The same person could stand on one list in several constituencies and keep only one seat. The 100 mandates in each election include 53 and 49 winners respectively who advanced when higher-ranked candidates won elsewhere.

Two spellings in 2002 differ from the official decision by one diacritic. In 2006 two winners on different lists have identical names. Preserve these distinctions in any identity review. A person’s entries in several constituencies belong to a single candidacy.

## The 2010 election

The [CVK decision and elected returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-2-october-2010-election) identify 100 winners in five constituencies. Two entries on one list have identical full names in different constituencies. Count them separately. The source numbers indicate the order of winners on each list. The detailed returns give original positions on 65 district lists. We reproduced all 1,235 scores and 100 election markers. Kurzeme has 165 result rows and 164 registered candidates in the statistics. The [original list](https://www.vestnesis.lv/ta/id/217476) and [Decision No. 52](https://www.vestnesis.lv/ta/id/217505) account for the difference. One removal on list 13 leaves 1,234 registrations nationwide. The archive retains all original positions. List 13 won no seats.

The printed lists and the detailed returns agree on the spelling and original position of all 100 winners. Keep the ballot spelling where two other sources put spaces around a hyphen. In 66 winning entries, the calculated rank differs from the original position.

## The 2011 election

The [published lists](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-17-september-2011-election) have 1,092 numbered entries across 63 constituency lists. Decision No. 85 and the CVK elected returns agree on 100 winners by list, constituency and full spelling. The elected returns give running numbers. The detailed returns confirm every original position. Recomputing all 1,092 scores reproduced the 100 election markers. The only tie at the cutoff was on list 3 in Kurzeme, where the earlier original position won. All 100 winners matched the printed lists by position and spelling. For 60 the final rank differed from the original position.

## The 2014 election

The [CVK XML and elected returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-4-october-2014-election) agree on 100 winners among 1,156 candidates. Take the original position from the ballot table and match it to the result by `KandID` within this election. The result table uses the same field name for the final rank. The two numbers differ for 60 winners.

The XML has `Statuss` equal to `Nav info` for all 1,156 results. We reproduced the 65 constituency list allocations from the XML votes and district seat counts, then selected the top ranks within each allocation. All 100 winners matched the unlinked candidacies by constituency, list, original position and full spelling. The elected returns confirmed the winning names on each constituency list.

## The 2018 election

The [CVK results](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-6-october-2018-election) matched all 1,461 registered candidacies on 16 lists in five constituencies. All 100 initial winners matched the elected file by result ID, constituency, list, original position and both name fields. Final ranks differed from original positions for 54 winners. Numbers restart on each constituency list. Under [sections 10–11](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=06.10.2018#p10) candidates had to agree in writing to stand and could appear on only one list in one constituency.

## The 2022 election

On 29 December 2026 we checked all 100 initial winners of the direct election on 1 October 2022 against the [five constituency returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-1-october-2022-election). [Section 10(3) of the election law](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=01.10.2022#p10) limited each candidate to one list in one constituency. Section 11, point 1 required signed agreement to stand. Section 15 provided for publication of the lists.

### How to verify a winning entry

1. In the [CVK open data](https://data.gov.lv/dati/dataset/14-saeimas-velesanas-sv2022), use the constituency section of the corresponding `candidate-list-results-nr-*.json` file. For Rīga two sections share a name. Select the constituency where `Department.Id` equals `Region.Id`. Locate the original position (`Number`) on the list. The 100 winners have only 19 distinct numbers. The final rank (`PlaceNumber`) differs from the original position for 62 winners.
2. Compare the national summary and the [elected file](https://data.gov.lv/dati/dataset/b89db791-7f89-4969-87ac-0700b2f541a0/resource/0cdfc497-baa6-425d-adb1-104e77cf9188/download/electedcandidates.json). We checked the election result ID, list, constituency, original position, rank, positive and negative marks, score and elected status. We used the result ID only during verification.
3. Check the [district lists](https://arhivs.cvk.lv/lv/14-saeimas-kandidatu-saraksti/) and the [elected returns](https://arhivs.cvk.lv/lv/14-saeima-ieveletie-deputati/). The combination of constituency, list, both mark counts and score located exactly one elected entry in every case. The archived full spelling agreed with the explicit `Name` and `Surname` fields for all 100 winners. Preserve both fields intact, including spaces and diacritics.

This evidence establishes one candidacy per winner in this contest. It does not identify a person on a different ballot. The 1,729 other candidacies still need identity review. Later replacements, personal vote counts and life dates fall outside this check.

## The 2026 election

We checked [all 100 initial winners](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-3-october-2026-election) against the 1,428 ballot entries and the official decision. For 56 winners the final rank differed from the original position. The full spellings agreed within each list and constituency. These returns do not separate given names from surnames. We kept the full ballot name intact and checked it against the separately published name fields.

## Identity checks

The [Latvian index](../data/lv.json) links 313 of the 600 original winning entries to 312 people. The other 287 retain their ballot spellings.

| Election | Initial wins | Linked wins | Awaiting a link |
| --- | ---: | ---: | ---: |
| 2010 | 100 | 30 | 70 |
| 2011 | 100 | 20 | 80 |
| 2014 | 100 | 35 | 65 |
| 2018 | 100 | 73 | 27 |
| 2022 | 100 | 100 | 0 |
| 2026 | 100 | 55 | 45 |

On 30 December 2026 we checked the [2010](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-2-october-2010-election), [2011](https://www.vestnesis.lv/laidiens/2011/09/05/nr/139), [2014](https://www.vestnesis.lv/op/2014/179.17) and [2026](https://www.vestnesis.lv/laidiens/2026/09/14/nr/176A) ballot publications against the election returns. The original position, list, constituency and name identify each winning entry. The 2010 and 2011 sources supply whole names. The 2026 publication also identifies the two name fields separately. The two 2010 namesakes had different birth years. Neither was assigned an ID.

To screen new IDs we compared all 600 winning entries, including unlinked ones. We left potential repeat winners unlinked where the same birth year and any name component recurred. We checked normalized spellings ignoring case, punctuation and diacritics. This review added 30 single-election IDs in 2010, 18 in 2011, eight in 2014 and 54 in 2026. We used the published years for verification only. We preserved earlier IDs and made no inference about the other candidacies of those people.

In [2014](#the-2014-election) we matched the ballot table to district results using `KandID` and checked the original list position, both name fields, list and constituency against the winning entry. Each winning name was unique among 1,156 candidates. The XML supplies no birth year. We checked for possible duplicates against all 200 later wins, including unlinked results. Both name fields repeated together for 47 winners. For 26 others at least one field recurred. This first pass linked 27 results. The six-election comparison above identified eight more entries with no matching name component and year.

We matched the [2018 candidate file](https://data.gov.lv/dati/dataset/cb8d1838-4edc-465c-865c-0f6574f74029/resource/91ff6a32-e723-4066-8473-424b1af3e274/download/candidates.json) and [2022 candidate file](https://data.gov.lv/dati/dataset/b89db791-7f89-4969-87ac-0700b2f541a0/resource/d525f4c7-83d0-4f9e-878a-2cda08a29ae0/download/candidates.json) to their respective elected files using the result ID, both name fields, constituency, list and original position. All 200 winners matched. Section 11, point 4(a) of the [2018](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=06.10.2018#p11) and [2022](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=01.10.2022#p11) election law required candidates to supply their birth year. We preserved `YearOfBirth` at year precision for the 173 linked entries in those two elections.

The result IDs apply only within their election. Both name fields together with the year were unique among the 1,461 valid entries in 2018 and separately among the 1,829 in 2022. For 25 earlier wins those three fields matched a 2022 winner. Two more shared one name field and the year. We left these 27 results without a person ID pending independent evidence.

We linked one 2026 result to an existing 2022 ID. The [2022 decision, point 1.5.1](https://www.vestnesis.lv/op/2022/202.2) and the [2026 decision, point 2.2.1](https://www.vestnesis.lv/op/2026/201.5) verify the initial wins. Both ballot name fields and the published year agree. [Latvian Public Media on 3 November 2026](https://www.lsm.lv/raksts/zinas/latvija/03.11.2026-jaunas-un-labi-zinamas-sejas-kas-ir-15-saeimas-deputati.a667748/) explicitly confirms election to the preceding Saeima. A similar entry from 2010 lacks that independent confirmation and remains separate.

## European Parliament in 2004

We matched all nine winners in [CVK Decision 37](https://www.vestnesis.lv/ta/id/90580) to their original positions among 245 nominations on 16 lists. The [identity checks](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2004.md#identity-checks) confirm four repeat winners using the election returns and shared references in Parliament’s directories. They stood on list 5 at positions 2 and 5 and headed lists 6 and 12. The winner on list 12 also has a verified 2011 Saeima win.

Four winners received new IDs. List 5 position 3 retains the original ballot name. The name and year match a 2010 Saeima winner in Rīga, but the link still needs independent evidence. A similar comparison for list 12 position 1 in Vidzeme leaves the 2010 entry open.

## European Parliament in 2009

The [2009 returns](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2009.md) confirm eight initial winners among 186 candidates. Seven have person links. The election records and European Parliament directories confirm three winners who also won in 2004 and three who won later, including the first candidate on list 12 in 2014. Two won both earlier and later. Three have only the 2009 win in the index. One recurring name also appears in the 2022 Saeima results. The name and year alone leave that comparison open.

## European Parliament in 2014

The [2014 returns](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2014.md) confirm eight initial winners among 170 candidates. We kept each ballot name intact. We checked the list and original position in the [30 April registrations](https://www.vestnesis.lv/laidiens/2014/04/30/nr/84) and compared names and years against all 617 existing Latvian wins. Among 54 pairs with a repeated name component, the years ruled out all 17 possible matches for the winner on list 1.

On [5 June 2014](https://www.saeima.lv/lv/aktualitates/aktualitates/22280-saeima-apstiprina-deputata-pilnvaras-lienei-liepinai-ilzei-verginai-un-marim-kucinskism-pastavigo-ma/) the Saeima explicitly identified three deputies of the 11th Saeima elected to the European Parliament. Their 2011 ballot entries on lists [11](https://www.vestnesis.lv/ta/id/235392) and [1](https://www.vestnesis.lv/ta/id/235382) agree with [list 9](https://www.vestnesis.lv/op/2014/84.21) and [list 11](https://www.vestnesis.lv/op/2014/84.23) in 2014. One pair received a shared ID. One joined an existing ID through the 2019 result. The third pair has a possible match in 2018 and awaits confirmation.

A 26 May 2019 election report published by [Neatkarīgā](https://nra.lv/politika/281929-neparveletie-deputati-vares-sanemt-8757-eiro-pabalstu-par-katru-ep-nostradato-gadu.htm) and [TV3](https://tv3.lv/zinas/latvija/politika/neparveletie-deputati-vares-sanemt-pabalstu-875770-eiro-apmera-par-katru-ep-nostradato-gadu/) explicitly identifies three returning winners. The [2019 registrations](https://data.gov.lv/dati/dataset/c5cc30b1-0dce-403b-a0b2-370defe4de6d/resource/bde3f657-959d-4bd3-9c52-fdb1539f1a40/download/candidates.json) and the 2014 ballots agree on spelling and year. All three now link to 2019 IDs, including the [winner also confirmed in 2024](#european-parliament-in-2019). The [2009 comparison](#european-parliament-in-2009) also confirms position 1 on list 12. Positions 3 and 4 on list 11 still require independent evidence.

Six of the eight 2014 wins have a person link. The comparison also identifies two additional 2011 parliamentary wins. The possible 2010 links remain open.

## European Parliament in 2019

The [CVK returns](https://github.com/poliitika/elections/blob/main/docs/LV-EP-2019.md) identify eight initial winners among 246 candidates. We verified all positions and ballot spellings against the [published lists](https://www.vestnesis.lv/laidiens/2019/05/02/nr/87). Original position and final rank coincided for all eight winners.

We compared the [2019 registrations](https://data.gov.lv/dati/dataset/c5cc30b1-0dce-403b-a0b2-370defe4de6d/resource/bde3f657-959d-4bd3-9c52-fdb1539f1a40/download/candidates.json) with all 609 existing Latvian wins, including unlinked entries. Two winners shared no name component and year together with an existing entry and received single-election IDs. For one [2018 winner](https://data.gov.lv/dati/dataset/cb8d1838-4edc-465c-865c-0f6574f74029/resource/91ff6a32-e723-4066-8473-424b1af3e274/download/candidates.json) the Saeima confirmed on [26 June](https://www.saeima.lv/lv/aktualitates/aktualitates/28111-mandatu-komisija-atbalsta-lemuma-projektu-par-pilnvaru-apstiprinasanu-deputatam-janim-iesalniekam/) and [8 July 2019](https://www.saeima.lv/lv/aktualitates/aktualitates/28143-deputats-janis-iesalnieks-iegust-pastavigo-mandatu/) that the deputy gave up the national mandate after election to the European Parliament. The 2014 Saeima result with the same name and year remains unlinked.

For five winners both ballot name fields and the year matched 2024 nominations on lists [1](https://www.vestnesis.lv/op/2024/96.3), [3](https://www.vestnesis.lv/op/2024/96.5), [5](https://www.vestnesis.lv/op/2024/96.7) and [15](https://www.vestnesis.lv/op/2024/96.17). On 10 June 2024 Neatkarīgā explicitly confirmed re-election for winners on [list 1](https://nra.lv/latvija/459768-kurs-no-deputatiem-ep-velesanas-bijis-nemiletakais-sabiedribas-vidu-un-sanemis-visvairak-svitrojumu.htm), [list 3](https://nra.lv/politika/459775-zile-gandarits-ka-isti-zdanokas-mantinieki-netika-ieveleti-ep.htm) and [list 5](https://nra.lv/latvija/459780-darbs-ep-varetu-but-diezgan-saspringts-ijabs-pauz-satraukumu-par-to-kas-notiek-eiropa.htm). [TV3](https://tv3.lv/zinas/latvija/politika/dombrovska-paliksana-eirokomisara-amata-silinas-rokas/) and its [second report](https://tv3.lv/zinas/latvija/politika/valdiba-jau-pavisam-driz-lems-par-dombrovska-virzisanu-eirokomisara-kreslam/) confirmed the fourth. The first position on list 15 in 2024 and the first on list 16 in 2019 share a new ID. The [2014 comparison](#european-parliament-in-2014) also links these wins to the 2011 Saeima result. The 2010 comparison remains open.

On [11 June 2024](https://nra.lv/neatkariga/politika/459883-jaunas-vienotibas-eiroparlamentariesi-jau-tagad-zina-ko-velas-darit-eiropa.htm) Neatkarīgā explicitly confirmed that the winner at position 3 on list 15 had been elected in 2019. This connects position 2 on list 16 in 2019 to the 2024 ID. The [2019 re-election report](#european-parliament-in-2014) also connects that winner to position 2 on list 11 in 2014.

All eight 2019 winners and eight of the nine 2024 winners now link to the index.

## European Parliament in 2024

We compared the nine initial European Parliament winners with all 600 Saeima wins. Five names had no recurring name component and birth year together. We checked the [2024 registrations](https://www.vestnesis.lv/laidiens/2024/05/20/nr/96) against the published years for the older and later ballots, including [2011](https://www.vestnesis.lv/ta/id/235387), [2014](https://www.vestnesis.lv/op/2014/180.16) and lists [5](https://www.vestnesis.lv/op/2026/176A.5) and [8](https://www.vestnesis.lv/op/2026/176A.8) in 2026. For two 2022 winners the names and years agreed. The [Saeima on 25 July 2024](https://www.saeima.lv/lv/aktualitates/33747-saeima-apstiprina-deputata-mandatu-jurgim-klotinam-un-ilzei-stobovai/) explicitly confirms both deputies’ election to the European Parliament. Two other winning names recurred in the Saeima results. One of those comparisons now has evidence through the 2014 and 2019 European returns.

The two repeat links use the 2022 CVK register and the Saeima comparison. We checked the corresponding 2024 nominations in Gazette items [5](https://www.vestnesis.lv/op/2024/96.5) and [6](https://www.vestnesis.lv/op/2024/96.6). Five single-election IDs at the first review and the [comparison with 2019](#european-parliament-in-2019) bring the 2024 total to eight linked wins. Together the Saeima and European Parliament results cover 334 linked wins by 320 people.

### Comparisons with earlier Saeima elections

The [2024 electoral decision](https://www.vestnesis.lv/op/2024/117.3) confirms the EP winners on lists [9](https://www.vestnesis.lv/op/2024/96.11) and [15](https://www.vestnesis.lv/op/2024/96.17). We checked two possible links against earlier returns.

* EP list 9, position 2. The [2018 Rīga list 10 results](https://data.gov.lv/dati/dataset/cb8d1838-4edc-465c-865c-0f6574f74029/resource/b49d0819-df72-42c8-ab4c-5d2ff5ffad90/download/candidate-list-results-nr-10.json) and [elected return](https://data.gov.lv/dati/dataset/cb8d1838-4edc-465c-865c-0f6574f74029/resource/5c7e6b4a-b732-468d-8237-5461a8ef9bf8/download/electedcandidates.json) confirm position 2. The [first sitting](https://www.saeima.lv/lv/sasaukumi/13-saeima/stenogrammas/latvijas-republikas-13-saeimas-rudens-sesijas-pirma-sede-2018-gada-6-novembri/) and [mandate proceedings of 11 June 2020](https://www.saeima.lv/lv/sasaukumi/13-saeima/stenogrammas/latvijas-republikas-13-saeimas-pavasara-sesijas-divdesmit-ceturta-attalinata-arkartas-sede-2020-gada-11-junija/) confirm the Saeima mandate. Neither confirms the 2024 election of that earlier winner.
* EP list 15, position 1. The [2010 decision](https://www.vestnesis.lv/ta/id/219792) and [2011 decision](https://www.vestnesis.lv/ta/id/237206) each confirm an initial win in Vidzeme. The [2010 list 2](https://www.vestnesis.lv/ta/id/215643) and [2011 list 1](https://www.vestnesis.lv/ta/id/235382) both give the first position. The [Saeima proceedings of 5 June 2014](https://www.saeima.lv/lv/sasaukumi/11-saeima/stenogrammas/latvijas-republikas-11-saeimas-pavasara-sesijas-septita-sede-2014-gada-5-junija/) refer to the end of the 2011 mandate. The [separate announcement of the European result](#european-parliament-in-2014) connects the 2011 mandate to the European wins in 2014, 2019 and 2024.

A recurring ballot name and year are insufficient to establish the connection. The 2018 and 2010 comparisons still require independent evidence.

## Reuse and corrections

The [source review](PUBLICATION.md#latvia) distinguishes the three CC0 datasets from the archived returns and the official gazette. A decision can confirm an outcome even when a different source supplies the data.

The 600 winning results from 2010 through 2026 passed the candidacy checks within their respective elections. The [public results](https://github.com/poliitika/candidacies#finland-and-latvia) cover all six elections. The ballot label describes the nomination for that election. It cannot establish party membership.

[Report a correction](CONTRIBUTING.md) by opening an issue or submitting a pull request. The [publication review](PUBLICATION.md) covers the electoral facts needed for verification, safeguards and retention. We do not rely on the research or journalism exceptions in [sections 31–32 of Latvia’s Personal Data Processing Law](https://likumi.lv/ta/id/300099-fizisko-personu-datu-apstrades-likums#p31).

# Latvia’s Saeima winners

## The 1993 election

The [national return](https://github.com/poliitika/elections/blob/main/docs/LV.md#5th-saeima-1993) assigns 100 seats to eight of the 23 lists. The election law required written consent and allowed the same candidate to stand in several constituencies under one list name. The five pre-election seat allocations and national list totals do not identify the winners. Check the original constituency returns, ballot numbers and decisions resolving multiple wins before assigning any of the 100 seats to people.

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

The [CVK XML and elected returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-4-october-2014-election) agree on 100 winners among 1,156 candidates. Take the original position from the ballot table and match it to the result by `KandID` within this election. The result table uses the same field name for the final rank. The two numbers differ for 60 winners. We verified all 100 results against the elected returns and validated them as unlinked candidacies.

## The 2018 election

The [CVK results](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-6-october-2018-election) matched all 1,461 registered candidacies on 16 lists in five constituencies. All 100 initial winners matched the elected file by result ID, constituency, list, original position and both name fields. Final ranks differed from original positions for 54 winners. Numbers restart on each constituency list. Under [sections 10–11](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=06.10.2018#p10) candidates had to agree in writing to stand and could appear on only one list in one constituency. The 100 results passed the candidacy checks without person links.

## The 2022 election

On 29 December 2026 we checked all 100 initial winners of the direct election on 1 October 2022 against the [five constituency returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-1-october-2022-election). [Section 10(3) of the election law](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=01.10.2022#p10) limited each candidate to one list in one constituency. Section 11, point 1 required signed agreement to stand. Section 15 provided for publication of the lists.

### How to verify a winning entry

1. In the [CVK open data](https://data.gov.lv/dati/dataset/14-saeimas-velesanas-sv2022), use the constituency section of the corresponding `candidate-list-results-nr-*.json` file. Locate the original position (`Number`) on that list in that constituency. The 100 winners have only 19 distinct numbers. The final rank (`PlaceNumber`) can differ from the original position.
2. Compare the national summary and the [elected file](https://data.gov.lv/dati/dataset/b89db791-7f89-4969-87ac-0700b2f541a0/resource/0cdfc497-baa6-425d-adb1-104e77cf9188/download/electedcandidates.json). We checked the election result ID, list, constituency, original position, rank, positive and negative marks, score and elected status. We used the result ID only during verification.
3. Check the [district lists](https://arhivs.cvk.lv/lv/14-saeimas-kandidatu-saraksti/) and the [elected returns](https://arhivs.cvk.lv/lv/14-saeima-ieveletie-deputati/). The combination of constituency, list, both mark counts and score located exactly one elected entry in every case. The archived full spelling agreed with the explicit `Name` and `Surname` fields for all 100 winners. Preserve both fields intact, including spaces and diacritics.

This evidence establishes one candidacy per winner in this contest. It does not identify a person on a different ballot. The 1,729 other candidacies still need identity review. Later replacements, personal vote counts and life dates fall outside this check.

## The 2026 election

We checked [all 100 initial winners](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-3-october-2026-election) against the 1,428 ballot entries and the official decision. For 56 winners the final rank differed from the original position. The full spellings agreed within each list and constituency. These returns do not separate given names from surnames. Keep the full ballot name intact.

## Reuse and corrections

The [CVK open data catalogue](https://data.gov.lv/dati/organization/cvk) lists CC0 datasets for the 2014, 2018 and 2022 elections. We could not verify equivalent terms for the 2010, 2011 or 2026 HTML returns. [Latvia’s Copyright Law](https://likumi.lv/ta/en/en/id/5138-copyright-law) excludes official decisions from copyright under section 6. Check database rights under sections 57–59 and any reuse conditions under [section 17 of the Freedom of Information Law](https://likumi.lv/ta/en/en/id/50601-freedom-of-information-law) separately.

The 600 winning results from 2010 through 2026 passed the candidacy checks within their respective elections. Only the 2022 group has reciprocal person links under private review. No cross-election links have been established. The ballot label describes a nomination. It cannot establish party membership. An agreement to stand and an open licence do not by themselves authorize a public identity index.

Before redistribution, assess the purpose, necessity, legal basis, possible disclosure of political opinions, notice to candidates and retention under [GDPR articles 5, 6, 9 and 14](https://eur-lex.europa.eu/eli/reg/2016/679/oj). Check the conditions in [sections 31–32 of Latvia’s Personal Data Processing Law](https://likumi.lv/ta/en/en/id/300099-personal-data-processing-law) before relying on research or journalism exceptions. Provide a private correction channel. Suspend disputed links during review, correct both records together and consider downstream copies, including Git history.

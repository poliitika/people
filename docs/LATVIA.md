# Latvia’s Saeima winners

## The 2010 election

The [CVK decision and elected returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-2-october-2010-election) identify 100 winners in five constituencies. Two entries on one list have identical full names in different constituencies. Count them separately. The source numbers indicate the order of winners on each list. Original positions and individual preference marks remain unverified.

## The 2011 election

The [published lists](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-17-september-2011-election) have 1,092 numbered entries across 63 constituency lists. Decision No. 85 and the CVK elected returns agree on 100 winners by list, constituency and full spelling. The elected returns give running numbers. We could verify the original list ranges but could not reconstruct individual preferences.

## The 2014 election

The [CVK XML and elected returns](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-4-october-2014-election) agree on 100 winners among 1,156 candidates. Take the original position from the ballot table and match it to the result by `KandID` within this election. The result table uses the same field name for the final rank. The two numbers differ for 60 winners.

## The 2018 election

The [CVK results](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-the-6-october-2018-election) matched all 1,461 registered candidacies on 16 lists in five constituencies. All 100 initial winners matched the elected file by result ID, constituency, list, original position and both name fields. Final ranks differed from original positions for 54 winners. Numbers restart on each constituency list.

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

The CVK publishes its open data under CC0. The ballot label describes a nomination. It cannot establish party membership. An agreement to stand and an open licence do not by themselves authorize a public identity index.

Before redistribution, assess the purpose, necessity, legal basis, possible disclosure of political opinions, notice to candidates and retention under [GDPR articles 5, 6, 9 and 14](https://eur-lex.europa.eu/eli/reg/2016/679/oj). Check the conditions in [sections 31–32 of Latvia’s Personal Data Processing Law](https://likumi.lv/ta/en/en/id/300099-personal-data-processing-law) before relying on research or journalism exceptions. Provide a private correction channel. Suspend disputed links during review, correct both records together and consider downstream copies, including Git history.

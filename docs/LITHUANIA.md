# Lithuania’s Seimas winners

## The 2024 election

On 29 December 2026 we checked the [initial allocation](https://github.com/poliitika/elections/blob/main/docs/LT.md#2024) against the Lithuanian Central Electoral Commission (VRK) [district register](https://pre-prod.vrk.lt/statiniai/puslapiai/rinkimai/1544/rnk1870/kandidatai/SeiKandidataiApygardose.html) and [15 candidate lists](https://pre-prod.vrk.lt/statiniai/puslapiai/rinkimai/1544/rnk1870/kandidatai/lrsKandidataiSarasai.html). The [Electoral Code](https://e-seimas.lrs.lt/rs/legalact/TAD/28a7cbf395fb11ef955ff95815eb5ce5/) provides for direct suffrage (Article 3) and concurrent candidacy (Article 74). VRK required [consent to nomination, item 10.6](https://pre-prod.vrk.lt/lt/2024-m-spalio-13-d-lietuvos-respublikos-seimo-rinkimai/partijos-teikiami-pareiskiniai-dokumentai) or a [personal declaration of self-nomination, item 1](https://pre-prod.vrk.lt/lt/2024-m-spalio-13-d-lietuvos-respublikos-seimo-rinkimai/asmens-issikelusio-kandidatu-i-seimo-0). These are the filing rules. We did not inspect individual applications.

All 141 [elected entries](https://pre-prod.vrk.lt/statiniai/puslapiai/rinkimai/1544/2/2148/rezultatai/lt/rezultataiIsrinktiNariai.html) matched registration and results within election 1544. We checked the VRK candidate reference, ballot name, district or list and original list position where applicable. These reports come from the same authority and do not establish identity across elections. Of the 53 list winners who also stood in a district, 23 reached the runoff. Their district results cannot count as additional seats.

Of the 141 winners, 121 stood on both ballots, three stood only in a district and 17 only on a list. A single candidacy needs room for both ballot entries, a separate outcome for each and the basis for one initial seat. Keep district votes by round separate from preference votes and preserve the original list position alongside the final rank.

The VRK catalogue lists three [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) sources. On 30 December 2026 all three interfaces were marked as under development. The catalogue alone does not establish coverage of all 141 initial winners or the terms for separate HTML reports.

- In the [elected members dataset](https://data.gov.lt/datasets/2015/versions/889/resource/13356), [`ar_isrinktas`](https://data.gov.lt/datasets/2015/versions/889/models/Isrinktas/) distinguishes election-day winners from replacements. A current roster may omit initial winners.
- The [preference votes dataset](https://data.gov.lt/datasets/2013/resource/13354) separates the [original and final list positions](https://data.gov.lt/datasets/2013/versions/1638/models/PirmumoBalsas/). Verify the scope of `kandidato_id` separately from `rink_kandidato_id`.
- The [vote returns](https://data.gov.lt/datasets/2012/versions/988/resource/13353) include [fields for round, district and votes](https://data.gov.lt/datasets/2012/versions/988/models/BalsavimoRezultatai/). Check them against the certified returns before linking the ballots.

## The 2020 election

Of [1,754 candidates](https://github.com/poliitika/elections/blob/main/docs/LT.md#lithuania-2020-seimas-election), 728 stood on both ballots, including 125 of the 141 initial winners. We checked the list rankings after excluding district winners. Two pairs of ranks and two nomination labels differed between sources. These discrepancies affected only unsuccessful candidates. The verified 70 list, three first-round and 68 runoff wins counted each person once.

## The 2016 election

The [district returns and list registers](https://github.com/poliitika/elections/blob/main/docs/LT.md#lithuania-2016-seimas-election) identify 1,415 candidates, including 644 on both ballots. Of 141 initial winners, 129 stood in both tiers. Four of the five self-nominated district winners also appeared on national lists. Check each ballot separately. The detailed registers and first-round returns agree on 673 district entries. The summary omits two.

## The 2012 election and two repeat elections

The [VRK vote tables](https://github.com/poliitika/elections/blob/main/docs/LT.md#checking-the-2012-initial-allocation-and-2013-repeat-elections) contain 1,927 distinct references, including 923 on both ballots. Of 139 initial winners, 111 stood in both tiers. The first round in district 52 and the runoff in district 48 were annulled. Keep their two March 2013 winners separate from the October allocation. The March returns for district 61 concern a different election.

## The 2008 election

The [district and list returns](https://github.com/poliitika/elections/blob/main/docs/LT.md#2008) contain 1,603 distinct references. Two entries in one district have identical ballot names. Of 764 who stood on both ballots, 120 won. The 141 winners include four self-nominated district candidates. Keep the reported ballot discrepancies open.

## The 2004 election

The [VRK returns](https://github.com/poliitika/elections/blob/main/docs/LT.md#2004) show 70 list winners, five first-round district winners and 66 runoff winners. Counting the 534 references shared by the two tiers once gives 1,251 candidates. Keep the district nomination separate from the national list.

## The 2000 election

The [VRK results](https://github.com/poliitika/elections/blob/main/docs/LT.md#2000) identify 1,271 participants. There were 582 on both ballots, including 114 of the 141 initial winners. All 71 district seats were decided in one round. In district 35 two candidates tied for first. Use the official elected entry to identify the winner. Excluding the 68 district winners who stood on lists gives the reported 70 list winners.

## The 1996 election and repeat elections

The [1996 returns](https://github.com/poliitika/elections/blob/main/docs/LT.md#1996) show 1,352 registered candidates, including 767 in both tiers. Of the 137 initial winners, 115 stood on both ballots. Four districts missed the turnout requirement. [Repeat elections](https://github.com/poliitika/elections/blob/main/docs/LT.md#repeat-elections-after-1996) filled seats in districts 56 and 58 in 1997. Districts 10 and 57 again missed the threshold in 1997, 1998 and 1999. Keep the later winners separate. The national list keys for 1996 refer to source order only.

## Reuse and privacy

The [VRK open data terms](https://pre-prod.vrk.lt/lt/atviri-duomenys) require attribution to VRK, compliance with Lithuanian law, accurate presentation and clarity about the source, conditions and official status. The calculations here are ours. The terms describe free reuse of open data. Their coverage of republication of a named candidate directory remains unverified.

Consent to nomination concerns the contest. Before publishing personal records, assess the purpose, necessity, legal basis, disclosure of electoral associations, notice, corrections and retention separately. The [Estonian assessment](IMPACT.md) cannot resolve these questions for Lithuania. We published no individual links or ballot records from this check.

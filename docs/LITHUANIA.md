# Lithuania’s Seimas winners

## Checking the winning entries

The [results](https://github.com/poliitika/candidacies#lithuania) cover all 1,122 initial seats in the eight general elections from 1996 to 2024. The [person index](../data/lt.json) links 300 of those wins. Each ID identifies one entry in one election. For 948 winners the two ballots describe the same candidacy.

On 30 December 2026 we checked each elected entry against Central Electoral Commission (VRK) registrations and results. Match the election-specific candidate reference across the national list and district register. Check ballot spelling, district nomination, original list position and final order where applicable. When vote tables have different reference systems, check the exact entry within the election and district, reconcile vote totals and verify the qualifiers and initial winners separately. Use the official elected entry to identify the seat. A candidate can win a list seat after losing a district runoff. Substitutes and repeat elections are outside these results.

The registers give names in a single field. We kept the registered spelling, removed result markers and preserved the original numbering. We checked normalized full names against the other country files. Starting with 2024, we also checked each earlier winner against every later Lithuanian win, including unlinked ones. We left a result unlinked when a name or a word in it recurred, ignoring punctuation, case and diacritics. This screens possible duplicates without deciding identity. No one was linked across elections. The 822 remaining results retain the ballot spelling and evidence for the win.

### Rules for standing

Article 55 of the [Constitution](https://www.wipo.int/wipolex/en/legislation/details/7067) provides for a direct, secret vote for 141 seats. The VRK archives for [1996](https://www.vrk.lt/statiniai/puslapiai/n/rinkimai/seim96/index.html) and [2000](https://www.vrk.lt/statiniai/puslapiai/n/rinkimai/20001008/index.html) refer to election law records 30611 and 105528 respectively. The [2000 calendar](https://www.vrk.lt/statiniai/puslapiai/n/rinkimai/20001008/grafikas.htm) gives filing and withdrawal dates and requires self-nominated candidates to return signature sheets. The precise wording of the consent requirements in force in these two elections remains unverified. For both, we checked the registered candidacy and the official election result.

Articles 4, 37, 38 and 42 of the election law provided for direct voting, consent to the nomination or a personal application, and standing on one nationwide list and in one district. Articles 44 and 45 covered withdrawal and publication. See the texts for [2004](https://e-seimas.lrs.lt/rs/actualedition/TAIS.1536/RysgZfoDkd/), [2008](https://e-seimas.lrs.lt/rs/actualedition/TAIS.1536/VoHquzbQBF/), [2012](https://e-seimas.lrs.lt/rs/actualedition/TAIS.1536/IKiWrwONuC/), [2016](https://e-seimas.lrs.lt/rs/actualedition/TAIS.1536/drzZSoVAMS/) and [2020](https://e-seimas.lrs.lt/rs/actualedition/TAIS.1536/rObbfPWswh/). The earlier consolidated texts are marked unofficial. Compare the enacted provisions on [personal application](https://e-seimas.lrs.lt/rs/legalact/TAD/TAIS.105528/) and consent in [2004](https://e-seimas.lrs.lt/rs/legalact/TAD/TAIS.224258/) and [2008](https://e-seimas.lrs.lt/rs/legalact/TAD/TAIS.318823/). For 2024 the Electoral Code applies. These rules describe candidacy. See the [separate assessment of the published fields](PUBLICATION.md#lithuania).

## The 2024 election

On 29 December 2026 we checked the [initial allocation](https://github.com/poliitika/elections/blob/main/docs/LT.md#2024) against the Lithuanian Central Electoral Commission (VRK) [district register](https://www.vrk.lt/statiniai/puslapiai/rinkimai/1544/rnk1870/kandidatai/SeiKandidataiApygardose.html) and [15 candidate lists](https://www.vrk.lt/statiniai/puslapiai/rinkimai/1544/rnk1870/kandidatai/lrsKandidataiSarasai.html). The [Electoral Code](https://e-seimas.lrs.lt/rs/legalact/TAD/28a7cbf395fb11ef955ff95815eb5ce5/) provides for direct suffrage (Article 3) and concurrent candidacy (Article 74). VRK required [consent to nomination, item 10.6](https://pre-prod.vrk.lt/lt/2024-m-spalio-13-d-lietuvos-respublikos-seimo-rinkimai/partijos-teikiami-pareiskiniai-dokumentai) or a [personal declaration of self-nomination, item 1](https://pre-prod.vrk.lt/lt/2024-m-spalio-13-d-lietuvos-respublikos-seimo-rinkimai/asmens-issikelusio-kandidatu-i-seimo-0). These are the filing rules. We did not inspect individual applications.

All 141 [elected entries](https://www.vrk.lt/statiniai/puslapiai/rinkimai/1544/2/2148/rezultatai/lt/rezultataiIsrinktiNariai.html) matched registration and results within election 1544. We checked the VRK candidate reference, ballot name, district or list and original list position where applicable. These reports come from the same authority and do not establish identity across elections. Of the 53 list winners who also stood in a district, 23 reached the runoff. Their district results cannot count as additional seats.

Of the 141 winners, 121 stood on both ballots, three stood only in a district and 17 only on a list. The two ballot entries share a candidacy ID and the winning tier identifies the seat. Keep district votes by round separate from preference votes and preserve the original list position alongside the final rank.

The 2020 and 2024 registers identify 1,754 and 1,740 candidates respectively. No election-specific candidate reference recurs between those elections. The results and registrations alone do not establish repeat wins.

The VRK catalogue lists three [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) sources. On 30 December 2026 all three interfaces were marked as under development. The catalogue alone does not establish coverage of all 141 initial winners or the terms for separate HTML reports.

- In the [elected members dataset](https://data.gov.lt/datasets/2015/versions/889/resource/13356), [`ar_isrinktas`](https://data.gov.lt/datasets/2015/versions/889/models/Isrinktas/) distinguishes election-day winners from replacements. A current roster may omit initial winners.
- The [preference votes dataset](https://data.gov.lt/datasets/2013/resource/13354) separates the [original and final list positions](https://data.gov.lt/datasets/2013/versions/1638/models/PirmumoBalsas/). Verify the scope of `kandidato_id` separately from `rink_kandidato_id`.
- The [vote returns](https://data.gov.lt/datasets/2012/versions/988/resource/13353) include [fields for round, district and votes](https://data.gov.lt/datasets/2012/versions/988/models/BalsavimoRezultatai/). Check them against the certified returns before linking the ballots.

## The 2020 election

Of [1,754 candidates](https://github.com/poliitika/elections/blob/main/docs/LT.md#lithuania-2020-seimas-election), 728 stood on both ballots, including 125 of the 141 initial winners. We checked the list rankings after excluding district winners. Two pairs of ranks and two nomination labels differed between sources. These discrepancies affected only unsuccessful candidates. The verified 70 list, three first-round and 68 runoff wins counted each person once.

## The 2016 election

The [district returns and list registers](https://github.com/poliitika/elections/blob/main/docs/LT.md#lithuania-2016-seimas-election) identify 1,415 candidates, including 644 on both ballots. Of 141 initial winners, 129 stood in both tiers. Four of the five self-nominated district winners also appeared on national lists. Check each ballot separately. The detailed registers and first-round returns agree on 673 district entries. The summary omits two.

The [register](https://www.vrk.lt/statiniai/puslapiai/rinkimai/102/rnk426/kandidatai/lrsKandidataiSarasai.html) and [preference results](https://www.vrk.lt/statiniai/puslapiai/rinkimai/102/1/1304/rezultatai/lt/rezultataiDaugmVrt.html) disagree on 12 final ranks. One district winner on list 7 has rank 44 in the register and 45 in the results. We kept 45 and flagged the discrepancy. Both orders give the same 70 list winners after skipping district winners and two separately marked entries, rank 7 on list 1 and rank 4 on list 5. We kept the combined wording for two self-nominations that also carry a district label.

## The 2012 election and two repeat elections

The [VRK vote tables](https://github.com/poliitika/elections/blob/main/docs/LT.md#checking-the-2012-initial-allocation-and-2013-repeat-elections) contain 1,927 distinct references, including 923 on both ballots. Of 139 initial winners, 111 stood in both tiers. The first round in district 52 and the runoff in district 48 were annulled. Keep their two March 2013 winners separate from the October allocation. The March returns for district 61 concern a different election.

The [list returns](https://www.vrk.lt/statiniai/puslapiai/2012_seimo_rinkimai/output_lt/rezultatai_daugiamand_apygardose/rezultatai_daugiamand_apygardose1turas.html) give original and final positions together. Five entries on list 3 have no final number. All 133 listed winners have both positions. One list winner also contested district 52. We kept the votes cast there and recorded only the list seat. In district 19 the register adds self-nomination wording absent from the elected table. We preserved the registration label and flagged the difference.

## The 2008 election

The [district and list returns](https://github.com/poliitika/elections/blob/main/docs/LT.md#2008) contain 1,603 distinct references. Two entries in one district have identical ballot names. Of 764 who stood on both ballots, 120 won. The 141 winners include four self-nominated district candidates. We used the distinct election references for the two identical spellings in district 70. In district 61 we kept the registered self-nomination wording and flagged its omission from the elected table. The published vote discrepancies remain open.

## The 2004 election

The [VRK returns](https://github.com/poliitika/elections/blob/main/docs/LT.md#2004) show 70 list winners, five first-round district winners and 66 runoff winners. Counting the 534 references shared by the two tiers once gives 1,251 candidates. For 17 district winners the overall elected table gives the national list label. The district registers agree with the separate round results on the actual district nominations. We kept the registered labels. [List 12](https://www.vrk.lt/statiniai/puslapiai/rinkimai/2004/seimas/rezultatai/rez_pirm_l_1832.htm) kept all 128 original positions without preference ranking. Other lists report rating components. We retained the two positions and omitted scores.

## The 2000 election

The [VRK results](https://github.com/poliitika/elections/blob/main/docs/LT.md#2000) identify 1,271 participants. There were 582 on both ballots, including 114 of the 141 initial winners. All 71 district seats were decided in one round. In district 35 two candidates tied for first. The [elected table](https://www.vrk.lt/statiniai/puslapiai/n/rinkimai/20001008/ril.htm-13%2B2.htm) assigns one the district seat and the other a list seat. We kept the surname-first spelling in the register. List 1 skips position 30 and list 3 kept its original order. Excluding the 68 district winners who stood on lists gives the reported 70 list winners.

## The 1996 election and repeat elections

The [1996 returns](https://github.com/poliitika/elections/blob/main/docs/LT.md#1996) show 1,352 registered candidates, including 767 in both tiers. Of the 137 initial winners, 115 stood on both ballots. Four districts missed the turnout requirement. [Repeat elections](https://github.com/poliitika/elections/blob/main/docs/LT.md#repeat-elections-after-1996) filled seats in districts 56 and 58 in 1997. Districts 10 and 57 again missed the threshold in 1997, 1998 and 1999. Keep the later winners separate. The national list keys for 1996 refer to [source order](https://www.vrk.lt/statiniai/puslapiai/n/rinkimai/seim96/rdsarl.htm-1.htm) only.

The [national return](https://www.vrk.lt/statiniai/puslapiai/n/rinkimai/seim96/rdl.htm) links to 19 preference tables. Sorting by descending points and breaking ties by original position reproduces their published order. We used this order for 130 ranks. Lists 2, 10, 14, 16 and 22 have no preference table. Two district winners stood on lists 2 and 10 and have original positions only. Skipping 62 district winners on lists gives all 70 list winners. Register 17 skips number 76. Register 3 repeats 15 and omits 42. The discrepancies there concern unsuccessful candidates.

The [first-round](https://www.vrk.lt/statiniai/puslapiai/n/rinkimai/seim96/rapgs1l.htm) and [runoff](https://www.vrk.lt/statiniai/puslapiai/n/rinkimai/seim96/rapgs2l.htm) candidate votes differ from the printed totals in three and thirteen districts respectively. We kept each individual vote count and checked the figures against the sums of candidate votes. The largest difference was 473 votes in the district 41 runoff. Of the 92 winners who reached a runoff, 65 won the district and 27 won on a list. Three list winners also contested districts that missed the turnout threshold.

## Reuse and privacy

The [VRK open data terms](https://pre-prod.vrk.lt/lt/atviri-duomenys) require attribution to VRK, compliance with Lithuanian law, accurate presentation and clarity about the source, conditions and official status. The calculations here are ours. The terms describe free reuse of open data. Their coverage of republication of a named candidate directory remains unverified.

Consent to nomination concerns the contest. Before publishing personal records, assess the purpose, necessity, legal basis, disclosure of electoral associations, notice, corrections and retention separately. The [Estonian assessment](IMPACT.md) cannot resolve these questions for Lithuania. See the [source review](PUBLICATION.md#lithuania) for the electoral evidence included here.

# Estonia: Riigikogu candidacies

Verified 2026-12-21. The [named results](https://github.com/poliitika/candidacies/blob/main/data/ee.json) count **candidacies, not distinct people**. The [person index](../data/ee.json) links 1,391 candidacies to 1,063 people. That includes all [968 candidates in 2023](RK2023.md) and 423 earlier candidacies. The 8,043 remaining results have no person link. This is not a census of repeat candidates.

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

## Cross-election evidence

159 people have 487 linked election results. We reused 64 existing 2023 UUIDs and assigned 95 new random UUIDs for documented historical groups. Linked historical results by year: 1992 **29**, 1995 **38**, 1999 **41**, 2003 **46**, 2007 **55**, 2011 **64**, 2015 **70**, 2019 **80**. We preserved all candidacy IDs and all original ballot spellings. The 128 `name_history` values preserve formatting differences, not evidence of legal name changes.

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
| 1992 → 1995 | 27 | 274 |
| 1995 → 1999 | 23 | 419 |
| 1999 → 2003 | 25 | 403 |
| 2003 → 2007 | 32 | 371 |

These are pair counts, not distinct people across all years. The study does not identify which ballots belong to the same person. Its aggregate totals are a coverage comparison, not evidence for individual links or an exact count of missing records.

## Archive discrepancies

Of the 9,435 candidacies in the national summaries, 9,434 are accounted for. The [statistical volume](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf) and the detailed returns differ in two elections:

- **1992:** the 25 independents listed on p. 38 all match results. One additional district 12 row is absent from that table and is excluded pending clarification. Zero votes alone are not a reason to exclude a candidacy.
- **1999:** the district results give 166 for Eesti Maarahva Erakond, against 167 on p. 50. The 1,884 observed results agree with [parliamentary table 1.1](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=9). No extra record was inferred.

For each election, ballot numbers are unique and votes reconcile for every group in every district, including independents and zero votes. Count each result once, excluding subtotals, duplicate mobile tables and overlapping national lists. The sibling `candidacies/tools/archive_ee.py` records the district source for each historical result. No party membership is inferred.

Keep the review files outside Git. See the [electoral scope](ESTONIA.md) and [outstanding decisions](IMPACT.md) on retention, rights and disclosure.

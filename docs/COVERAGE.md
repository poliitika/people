# Estonia: Riigikogu candidacies

Local verification, 2026-12-21. The counts below are **candidacies, not distinct people**. Only the [2023 index](RK2023.md) has persistent person IDs (968). The [named results](https://github.com/poliitika/candidacies/blob/main/data/ee.json) have separate, persistent candidacy UUIDs. Earlier elections are included without links to the [person index](../data/ee.json).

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

Of the 9,435 candidacies in the national summaries, 9,434 are accounted for: 8,466 without a person link and 968 indexed. The [statistical volume](https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf) and the detailed returns differ in two elections:

- **1992:** the 25 independents listed on p. 38 all match results. One additional district 12 row is absent from that table and is excluded pending clarification. Zero votes alone are not a reason to exclude a candidacy.
- **1999:** the district results give 166 for Eesti Maarahva Erakond, against 167 on p. 50. The 1,884 observed results agree with [parliamentary table 1.1](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=9). No extra record was inferred.

For each election, ballot numbers are unique and votes reconcile for every group in every district, including independents and zero votes. Count each result once, excluding subtotals, duplicate mobile tables and overlapping national lists. The sibling `candidacies/tools/archive_ee.py` records the district source for each historical result. No party membership is inferred.

Keep the review files outside Git. See the [electoral scope](ESTONIA.md) and [outstanding decisions](IMPACT.md) on retention, rights and disclosure.

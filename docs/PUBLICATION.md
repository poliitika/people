# Public election results outside Estonia

## National parliaments in Finland, Latvia and Lithuania

On 29–30 December 2026 we checked the sources for [3,322 initial wins](ROADMAP.md#priority-contests) in 22 direct parliamentary elections. Candidacy and outcome are public facts. Open files support 1,900 results in Finland and Latvia. In Lithuania the official decisions, electoral registers and vote tables support 1,122 initial wins. The review below distinguishes those facts from reuse of entire source tables.

The [public results](https://github.com/poliitika/candidacies) cover 3,322 wins. The [person index](../README.md#country-files) links 1,480 of them to 1,095 people. The other 1,842 results retain their ballot names. A person may win more than once.

| Election | Wins | Source for an individual result |
| --- | ---: | --- |
| Finland 1995, 1999 | 400 | Statistics Finland, parliamentary election results workbooks and printed reports. |
| Finland 2003, 2007 | 400 | Statistics Finland, StatFin archive, 15 constituency tables per election under CC BY 4.0. |
| Finland 2011, 2015, 2019, 2023 | 800 | Ministry of Justice nomination and inspection files. The Ministry permits free use. |
| Latvia 2018, 2022 | 200 | The election commission (CVK) provides list results and elected candidates under CC0. |
| Latvia 2014 | 100 | Reproduce the winning ranks from the CC0 results XML and the constituency seat counts. Use the elected return to check the outcome. |
| Latvia 2010, 2011, 2026 | 300 | The CVK archive gives the results. We verified the seat assignments and original ballot positions separately. |
| Lithuania 1996–2024 | 1,122 | VRK registrations and initial elected returns, with each ballot checked separately. |

## Finland

The [1995 results](https://stat.fi/tk/he/vaalit/vaalit95/risvaa.xls) and [1999 results](https://stat.fi/tk/he/vaalit/vaalit99/ehdokas.xls) are public tables from Statistics Finland. We selected starred rows, removed the election marks and padding, matched the nomination headings and retained personal votes. We used the [printed tables](ROADMAP.md#finland-in-1995-and-1999) to check these results. The [1985 amendment](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1985/370) to the Parliamentary Elections Act, §§ 29, 31 d and 31 f, required signed declarations from the candidates in 1995. In 1999 the [Election Act](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/1998/714), §§ 110–111, 122 and 124, required signed agreement to stand and restricted multiple nominations.

Statistics Finland publishes the [2003](https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin_Passiivi/evaa/oi57_statfin_ehdok01_2003_fi.px) and [2007](https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin_Passiivi/evaa/oi57_statfin_ehdok01_2007_fi.px) parliamentary returns under its [terms of use](https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The links show constituency 01. Use the table cited by each result. Select all `Ehdokas` values, the matching `Alue` code from `VP01` to `VP15` and three `Äänestystiedot` fields. Read `Sar1` for the ballot number, `Sar3` for personal votes and `Sar5` for status. Keep status 1. Status 2 means substitute. We expanded list abbreviations against the constituency allocations, verified names in the [Ministry reports](ROADMAP.md#finland-in-2003-and-2007) and placed given names first. The same licence covers the two earlier public spreadsheets. The Ministry’s HTML archives have separate terms.

For 2011–2023 we checked both download notices for each election. The Ministry describes the files as open and leaves responsibility for lawful handling of personal data with the user. Cite the Ministry, election and file. The notices name no specific Creative Commons licence.

| Year | Nominations | Results |
| --- | --- | --- |
| 2011 | [CSV](https://tulospalvelu.vaalit.fi/EKV-2011/en/ladattavat_tiedostot_ehd.html) | [Inspection files](https://tulospalvelu.vaalit.fi/EKV-2011/en/ladattavat_tiedostot.html) |
| 2015 | [CSV](https://tulospalvelu.vaalit.fi/E-2015/en/ladattavat_tiedostot_ehd.html) | [Inspection files](https://tulospalvelu.vaalit.fi/E-2015/en/ladattavat_tiedostot.html) |
| 2019 | [CSV](https://tulospalvelu.vaalit.fi/EKV-2019/en/ladattavat_tiedostot_ehd.html) | [Inspection files](https://tulospalvelu.vaalit.fi/EKV-2019/en/ladattavat_tiedostot.html) |
| 2023 | [CSV](https://tulospalvelu.vaalit.fi/EKV-2023/en/ladattavat_tiedostot_ehd.html) | [Inspection files](https://tulospalvelu.vaalit.fi/EKV-2023/en/ladattavat_tiedostot.html) |

The [Election Act](https://www.finlex.fi/fi/lainsaadanto/1998/714) requires signed agreement to stand (§§ 122 and 124), public candidate lists (§§ 41 and 44) and publication of results (§ 94). These files come from the public results service. The national candidate register has separate disclosure rules (§§ 43 and 187). The notices above do not establish terms for the [2003](https://tulospalvelu.vaalit.fi/E2003/) and [2007](https://tulospalvelu.vaalit.fi/E2007/) HTML archives.

## Latvia

Section 11 of the Saeima Election Law required signed agreement to stand in each of the six elections. Compare the [2010](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=02.10.2010#p11) and [2026](https://likumi.lv/ta/id/35261-saeimas-velesanu-likums?version_date=03.10.2026#p11) texts. The [CVK catalogue](https://data.gov.lv/dati/organization/cvk) lists [2014](https://data.gov.lv/dati/dataset/2014-gada-12-saeimas-velesanu-rezultati-un-veletaju-aktivitate), [2018](https://data.gov.lv/dati/dataset/13-saeimas-velesanas) and [2022](https://data.gov.lv/dati/dataset/14-saeimas-velesanas-sv2022) under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). The [2014 calculation](LATVIA.md#the-2014-election) matters because the file contains no usable winner flag.

For [2010](LATVIA.md#the-2010-election), [2011](LATVIA.md#the-2011-election) and [2026](LATVIA.md#the-2026-election), the CVK returns independently identify the winners. For these 300 wins we checked the ranking, allocation and original position in the CVK returns. We recorded the electoral facts of each winning entry and omitted the source tables, ranking scores and biographical fields. We also checked decisions and ballot positions in *Latvijas Vēstnesis*. The [gazette](https://www.vestnesis.lv/atkalizmantosana) requires users to agree on reuse of its material in writing and specify the intended product or service. Citing a decision to check a result obtained from CVK is a separate use. See [section 18](https://likumi.lv/ta/id/249322-oficialo-publikaciju-un-tiesiskas-informacijas-likums#p18) and the [Freedom of Information Law, sections 11¹ and 17](https://likumi.lv/ta/id/50601-informacijas-atklatibas-likums#p11_1).

We could not confirm open terms for the [CVK archive](https://arhivs.cvk.lv/) or find equivalent CC0 datasets for these three elections. The 2011 open package covers a referendum. The [Copyright Law](https://likumi.lv/ta/id/5138-autortiesibu-likums#p6) excludes official decisions under section 6 and addresses substantial or repeated database extraction separately in sections 57–59.

## Lithuania

The [Seimas checks](LITHUANIA.md#checking-the-winning-entries) cover eight direct elections. We cite the Central Electoral Commission (VRK) for the electoral facts of each initial win. A single seat can require checking two nominations, an original list position, a preference order and two rounds of district voting. Keeping these fields separate lets a reader verify the seat without counting a dual candidacy twice. We omit candidate profile links, electoral system identifiers for people and unrelated information.

The [Lithuanian copyright law](https://www.wipo.int/wipolex/en/legislation/details/21605), Article 5(1)–(2), excludes individual data and official decisions from copyright. Articles 61–63 address database rights separately. [Directive (EU) 2019/1024](https://eur-lex.europa.eu/eli/dir/2019/1024/oj), Articles 1(4), 1(6) and 3, limits the use of public-sector database rights for documents within its scope and preserves data protection obligations. We report the winning entries in our own format and cite the official sources. The HTML reports carry no confirmed Creative Commons licence. The open data catalogue terms apply to the datasets it identifies. This independent compilation has no official status.

## European Parliament in 2024

On 30 December 2026 we checked 297 initial wins in eleven countries. The [election notes](https://github.com/poliitika/elections#european-parliament-in-2024) give the official results, relevant rules for standing and reuse terms. These counts are separate from the national parliamentary results above.

[Austria](https://github.com/poliitika/elections/blob/main/docs/AT-EP-2024.md) · [Croatia](https://github.com/poliitika/elections/blob/main/docs/HR-EP-2024.md) · [Czechia](https://github.com/poliitika/elections/blob/main/docs/CZ-EP-2024.md) · [Denmark](https://github.com/poliitika/elections/blob/main/docs/DK-EP-2024.md) · [France](https://github.com/poliitika/elections/blob/main/docs/FR-EP-2024.md) · [Hungary](https://github.com/poliitika/elections/blob/main/docs/HU-EP-2024.md) · [Portugal](https://github.com/poliitika/elections/blob/main/docs/PT-EP-2024.md) · [Slovakia](https://github.com/poliitika/elections/blob/main/docs/SK-EP-2024.md) · [Slovenia](https://github.com/poliitika/elections/blob/main/docs/SI-EP-2024.md) · [Spain](https://github.com/poliitika/elections/blob/main/docs/ES-EP-2024.md) · [Sweden](https://github.com/poliitika/elections/blob/main/docs/SE-EP-2024.md)

We checked each winner against the list, original ballot position and official allocation. We checked for duplicate names within the election and screened for possible overlaps with the existing index, including unlinked results. The new IDs identify one verified appearance each. They carry no dates of birth, personal background or cross-election claims.

Austria, France and Slovenia publish separate name fields. We used the complete given-name and family-name fields for display. Two Slovenian results include a title, which remains in `ballot_name`. Four Swedish winners have a different spelling in the elected column. We kept the printed form and flagged those results. The Swedish decision’s preference counts and list order independently verify the positions.

Individual preference marks let readers check why someone won ahead of a higher-listed candidate. Czech and Slovak voters could mark two candidates. In Denmark the initial allocation and original positions are verified but individual counts remain open. France, Hungary, Portugal and Spain used closed lists. Five Spanish winners have a different name form in the proclamation. Each matched the original list, the order in which the seat was awarded and the unique last two words of the name on that list. We kept the nomination spellings and flagged these cases. We excluded substitute positions from the winning entries.

## What readers need to verify a win

We apply the same [electoral scope](CONTRIBUTING.md#who-qualifies) as in [Estonia](ESTONIA.md#working-rule-for-election-verification). Our assessment under [GDPR Article 6(1)(f)](https://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.03/DOC_1#art_6) concerns one election at a time.

- **Purpose.** Readers can verify who won each seat and reproduce the allocation across archives with different formats. Counts answer how many seats a list won. Identifying the winning entry requires the ballot spelling and enough information to locate it in the official return.
- **Necessity.** Keep the election, constituency, ballot number or original list position, nomination, ballot spelling, result and source. A source link suffices for a single lookup. A consistent table lets readers reconcile every entry with the allocations. Individual votes are relevant when checking Finnish vote totals. Latvian ranking scores are not individual votes. A result can stand without a person ID, a birth date or a link to another election.
- **Balance.** Deliberately standing for election and winning a public mandate favour named verification. A dated result limits the risk of treating a past nomination as a current affiliation. Public Git history also makes errors easier to copy and harder to recall. This assessment supports the current result for each seat. It does not establish a need for a permanent history of changes or links across elections. Omit uncertain links and unrelated details.

Where a nomination reveals political opinions, [Article 9(2)(e)](https://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.03/DOC_1#art_9) concerns only what the candidate deliberately made public. Signed agreement to stand on a public ballot supports that assessment for the specific nomination. The election authority establishes the result. We do not rely on implied consent to reuse or infer membership or beliefs. See [C‑446/21, paragraphs 77–83](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62021CJ0446) and the [European Data Protection Board election statement, note 1](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb-2019-03-13-statement-on-elections_en.pdf#page=2).

## Verifying repeat winners

The separate purpose of the person index is to distinguish individual winners from seats won. Counting one person for every result overcounts repeat winners. Merging matching names can assign someone else's nomination to a candidate. The same legitimate interest in checking electoral outcomes extends to identifying repeat wins when the electoral record supports the connection.

In [Finland](ROADMAP.md#linking-finnish-winners), 241 people have more than one linked win. The Ministry’s comparisons and the [Åland and Helsinki reports](ROADMAP.md#earlier-finnish-links) let readers check the links without a birth date. In [Latvia](LATVIA.md#identity-checks), the 2018 and 2022 candidate files give birth years. We retain the year to distinguish namesakes and check the candidate against the correct ballot. A matching name and year alone leave identity across elections unresolved. For the one linked pair, a separate election report explicitly confirms re-election.

Public links make it easier to combine historical nominations or mistake a past result for a current affiliation. The index limits these links to verified elections, preserves the dated evidence and omits uncertain matches. It includes no other offices, membership records or national identifiers. Recheck the underlying results if an earlier link changes. A disputed match can affect several elections.

## Corrections and retention

Use a public [issue or pull request](CONTRIBUTING.md) to correct a record. Give the record reference and official evidence. A reporter need not be the candidate. Correct both sides of any affected link. Review copies under project control and notify recipients where required by Article 19. Forks, old commits and downloads can retain earlier versions. Remove working copies after integration or rejection. Reassess the need to keep each field when updating the dataset.

For indirectly collected data, [Article 14](https://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.03/DOC_1#art_14) generally requires information within a reasonable time, at the latest within one month or at first communication or disclosure if earlier. The publisher's identity, notice and any applicable exception remain to be documented. To rely on disproportionate effort, weigh the effort against the impact on candidates and record safeguards, including public information. See [transparency guidelines, paragraphs 61–66](https://www.edpb.europa.eu/system/files/documents/2023-09/wp260rev01_en.pdf#page=30). The project cannot claim an exemption solely because the election authority must publish the result.

Assess risk across the whole project, including [existing links](COVERAGE.md#linked-records). [Articles 35 and 36](https://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.03/DOC_1#art_35) require a prior impact assessment for likely high risk, including large-scale processing of special categories, and prior consultation if high risk remains after safeguards.

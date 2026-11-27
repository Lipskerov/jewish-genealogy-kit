---
name: jewish-archives
description: Registry of archives, databases and digitized sources for Jewish genealogy — Russian Empire (Ukraine, Belarus, Lithuania, Latvia, Moldova, Russia), Poland, Austria-Hungary/Galicia, Germany, Romania, plus Holocaust, emigration, Israel, USA and DNA. Use whenever the question is "where do I find this record", "is this town's metrical book digitized", "which archive holds X", or before any search for a birth/marriage/death, revision list, census, military, repression, Holocaust or immigration record.
---

# Where to find the document

**Full access matrix — every resource with account needs and whether Claude can reach it directly, via Claude in Chrome, or only through the owner: `ACCESS.md` in the project root. Read it before any search.**

**URLs change. Verify on opening.** Reachability was tested by script on 2026-11-27:
`OK` = page opened · `browser` = site blocks scripts (403) — open it in the owner's browser, often with a free login ·
`geo` = no answer from outside the country (Russian state sites often block foreign IPs) — try later, VPN, or a helper.
If a link is dead, search for the new address and record the move in `01_SOURCES/searched.md`. Never guess.

## 0. The order of attack

1. Family: interviews, home papers, photos (both sides).
2. Free indexes, **all name variants**: JewishGen → FamilySearch → Yad Vashem → war databases.
3. Free **images** of the actual books: Wikimedia Commons, JewishGen image data, FamilySearch films, national archive portals.
4. Volunteer help: ViewMate (translation), JewishGen SIG/KehilaLinks, VGD forum, Facebook groups "Tracing the Tribe".
5. Paid: archive genealogical requests, a local researcher, reading-room visit by a proxy.

## 1. What each document gives

| Need | Document | Period |
|---|---|---|
| Birth / marriage / death / divorce, Jews, Russian Empire | Metrical books of the (crown) rabbi, per community. Two halves: Russian + Hebrew | ~1835–1918 (best coverage after 1850s) |
| Family composition, ages, moves | Revision lists (*revizskie skazki*) 1795, 1811, 1816, 1834, 1850, 1858 (+ supplementary); then family lists (*posemeinye spiski*) for conscription, 1874+ | 1795–1858, 1870s–1910s |
| Everyone in the household on one date | 1897 All-Russian census (survival fragmentary); Polish/Austrian censuses; 1926/1939 Soviet (personal sheets mostly destroyed) | |
| Address, occupation by year | City directories ("Vsya Moskva", "Ves Peterburg", provincial address-calendars), voter lists, merchant guild lists, box-tax lists | 1850s–1930s |
| Births / marriages / deaths after the revolution | Civil registry (ZAGS / RAGS / USC). Records <75–100 years → direct descendants with kinship proof | 1918/1919 → |
| Poland, Galicia | Civil-religious registers (*akta stanu cywilnego*) — Napoleonic format, very complete | 1808/1826 → |
| Repression | Investigation files (FSB/SBU/KGB archives), rehabilitation files | 1918–1991 |
| War | WWI: service records, award cards, POW and casualty cards. WWII: call-up lists, award sheets, loss reports, POW cards | 1914–1918, 1941–1945 |
| Holocaust | Pages of Testimony, deportation lists, ghetto registers, ITS/Arolsen files | 1933–1950s |
| Emigration | Passenger manifests, naturalization papers, passport applications, landsmanshaftn | 1880 → |
| Burial | Gravestones (Hebrew inscription gives the father's name!), cemetery registers, burial society books | |

## 2. Big international databases (start here)

| Resource | URL | Access | Use for |
|---|---|---|---|
| **JewishGen** — Unified Search, ~30M records | https://www.jewishgen.org/databases/all/ | OK, free login | indexes of Russian Empire metrical books, revision lists, Polish/Galician records, burials. Daitch–Mokotoff soundex — **verify hits, soundex gives false "matches"** |
| JewishGen Family Finder (JGFF) | https://www.jewishgen.org/jgff/ | OK, free login | who else researches the same surname + town; contact them |
| **JewishGen ViewMate** | https://www.jewishgen.org/viewmate/ | OK, free login | volunteers translate Hebrew/Yiddish/Russian/Polish on your scan. One image per request, ≤500 KB |
| JewishGen Communities / Gazetteer | https://www.jewishgen.org/communities/ | OK | town name variants, district/province, which archive; distance from known places |
| KehilaLinks | https://kehilalinks.jewishgen.org/ | OK | per-town pages: history, lists, photos, yizkor extracts |
| Yizkor Book project | https://www.jewishgen.org/yizkor/ | OK | memorial books of destroyed communities, translations, necrologies |
| JOWBR (burials) | https://www.jewishgen.org/databases/cemetery/ | OK | gravestone photos and indexes worldwide |
| JewishGen image data | https://data.jewishgen.org/ | OK | free scans of metrical books (Ukraine etc.) linked from search results |
| JewishGen Ukraine / Belarus research divisions | https://www.jewishgen.org/belarus/ | OK (Ukraine page: no answer by script — open in browser) | regional databases, archive guides |
| **FamilySearch** | https://www.familysearch.org/ | browser, free login | films of metrical books & revision lists (Russian Empire, Poland, Ukraine…). Catalog → "Places" → town/province. Many images are browse-only (not indexed) — read page by page. Research Wiki has per-country guides |
| **Wikimedia Commons** | https://commons.wikimedia.org/ | OK | **free scans of Ukrainian state archives' Jewish metrical books** (DAARK Crimea, DAOO Odessa, DADnO Dnipro, others). Use `scripts/commons_search.py`. See §3 |
| JewAge | https://www.jewage.org/ | browser (bot-protected; `scripts/jewage_fetch.py` gets past it) | Russian-language trees and biographies — `[C]` only |
| Geni | https://www.geni.com/ | OK | big shared tree; often has Jewish projects per town — `[C]` |
| MyHeritage | https://www.myheritage.com/ | OK, paid for records | trees, record matches, DNA; Family Tree Builder (free desktop) imports GEDCOM — `[C]` |
| Ancestry | https://www.ancestry.com/ | browser, paid | US/UK immigration, naturalization, census — strongest for emigrant branches |
| Steve Morse One-Step tools | https://www.stevemorse.org/ | OK | better search forms for Ellis Island, US census, calendars, Hebrew/Cyrillic converters |
| Avotaynu | https://www.avotaynu.com/ | OK | surname dictionaries (Beider), journal, guides |
| IAJGS | https://www.iajgs.org/ | OK | local Jewish genealogy societies worldwide; cemetery project |
| YIVO | https://www.yivo.org/ | OK | Eastern European Jewish archives, encyclopedia |
| Center for Jewish History | https://www.cjh.org/ | OK | YIVO, AJHS, Leo Baeck Institute (German Jews) collections |
| Routes to Roots | https://www.routestoroots.org/ | OK | inventory of which records survive in which archive (Poland, Ukraine, Belarus, Lithuania) |
| Sephardic genealogy | https://www.sephardicgen.com/ | OK | Sephardic/Ottoman/North African sources |
| Israel Genealogy Research Association | https://www.isragen.org.il/ | OK | British Mandate Palestine records, Israeli databases |

## 3. Free archive scans on Wikimedia Commons — the trick that unlocked the original project

Ukrainian state archives published thousands of metrical-book scans to Commons. In one project it gave more than
JewishGen's viewer: Crimea (ДААРК) 358+ files, Odessa (ДАОО) 561, Dnipro/Ekaterinoslav (ДАДнО) 208.

```
python3 scripts/commons_search.py 'intitle:"ДАОО 39"'          # Odessa rabbinate fond 39
python3 scripts/commons_search.py 'ДААРК 142'                   # Crimea
python3 scripts/commons_search.py 'ДАДнО 193' && python3 scripts/commons_search.py 'ДАДО 193'
python3 scripts/commons_search.py 'Метрична книга рабина'       # generic Ukrainian
```
- Try every prefix spelling (ДАДнО **and** ДАДО; Latin "DAOO"; Ukrainian vs Russian words: Народження/рождение, Шлюб/брак, Смерть).
- File names carry fond-opis-delo and years → write them into `searched.md` and cite them.
- Also check: category pages "Metrical books of …" and the uploader's other uploads.

## 4. Country registries

### Ukraine
- State archive portal: https://www.archives.gov.ua/ (browser) — links to all oblast archives (ДАОО Odessa, ДАКО Kyiv, ДАЖО Zhytomyr, ДАВіО Vinnytsia, ДАХмО Khmelnytskyi, ДАЧО Chernihiv, ДАПО Poltava, ДАДнО Dnipro, ДАХО Kherson, ДАМО Mykolaiv…). Many oblast archives publish scans on their own sites and on Commons.
- Crown-rabbi books: usually fond "Rabbinate of <town>" or the consistory / city duma; duplicates went to the provincial administration — if one copy is lost, look for the other.
- **Law 316-VIII (09.04.2015)**: Soviet repressive-organ archives (SBU, MVD) — access for *anyone*, no proof of kinship, free reading room, copies at cost, own photography allowed; personal-data law does not apply. Frame as "запит на публічну інформацію" → answer within **5 working days**.
- Archives in occupied territories (Donetsk, Luhansk, Crimea) — not reachable normally; look for scans on Commons/JewishGen/FamilySearch and for duplicate copies in other archives.

### Russia
| Resource | URL | Access | Use for |
|---|---|---|---|
| Yandex Archive search (handwriting OCR) | https://yandex.ru/archive/ | OK | full-text search in recognized metrical books (some Jewish), revision lists. **OCR errors on surnames — open the scan** |
| Moscow Central State Archive (ЦГА Москвы) | https://cgamos.ru/ | browser/geo | digitized Moscow metrical books, personal files of institutions, guide |
| Archives of Russia (guide to fonds) | https://rusarchives.ru/ | geo | which archive holds which fond |
| Pamyat Naroda (WWII) | https://pamyat-naroda.ru/ | browser | award sheets, call-up lists, loss reports, hospital records — birth year, birthplace, next of kin + address |
| OBD Memorial (WWII losses) | https://obd-memorial.ru/ | OK | killed/missing, POW cards, family address |
| Podvig Naroda (WWII awards) | https://podvignaroda.ru/ | OK | award documents |
| Memory of the Heroes of the Great War (WWI) | https://gwar.mil.ru/ | geo | WWI service records, award cards, POW and casualty lists (Jewish soldiers, doctors) |
| Open List (repression victims) | https://ru.openlist.wiki/ | OK | victims with file numbers and archives |
| Memorial database | https://base.memo.ru/ | geo | repression victims (mirror sites exist) |
| Elektronekrasovka (Moscow library) | https://electro.nekrasovka.ru/ | OK | "Vsya Moskva" directories, Moscow newspapers |
| National Electronic Library (НЭБ) | https://rusneb.ru/ | OK | digitized books, directories, newspapers |
| VGD forum (All-Russia Family Tree) | https://forum.vgd.ru/ | OK | topics per surname, per town, per fond; volunteer look-ups — `[C]` |
| Civil registry (ZAGS) | via regional ZAGS / Gosuslugi | in person | 20th-c. records; descendants with kinship chain |

### Belarus
- Archives portal: https://archives.gov.by/ (OK). National Historical Archive (Minsk, Grodno) hold metrical books and revision lists.
- JewishGen Belarus SIG has translated revision lists and box-tax lists.

### Lithuania / Latvia
- **LitvakSIG**: https://www.litvaksig.org/ (OK) — All-Lithuania database: revision lists, metrical books, tax lists (Vilna, Kovno, parts of Grodno/Suwalki).
- Lithuanian digital heritage **epaveldas**: https://www.epaveldas.lt/ (OK) — scans of metrical books of Lithuanian State Historical Archive.
- Latvia: Raduraksti (Latvian State Historical Archive scans) — search for the current address.

### Poland (incl. Congress Poland & Galicia)
- **JRI-Poland**: https://www.jri-poland.org/ (OK) — index of Jewish vital records, links to scans. Best single Poland resource.
- **Szukajwarchiwach**: https://szukajwarchiwach.gov.pl/ (browser) — Polish State Archives' scans; huge, free.
- AGAD (Central Archives of Historical Records, Galician records from today's Ukraine): https://agad.gov.pl/ (OK).
- **Gesher Galicia**: https://www.geshergalicia.org/ (OK) — Galician inventories, cadastral maps, school records.
- Polish records are bilingual (Polish/Russian after 1868 in Congress Poland); surname use is reliable earlier than in Russia.

### Austria / Czech / Hungary
- **GenTeam**: https://www.genteam.at/ (OK, free login) — Vienna IKG records, Austrian/Czech/Hungarian indexes.
- Czech: regional archives publish Jewish registers (*matriky*) online. Hungary: FamilySearch films of Jewish registers.

### Germany
- Bundesarchiv Memorial Book (Gedenkbuch): https://www.bundesarchiv.de/gedenkbuch/ (OK) — Jewish victims from Germany.
- Leo Baeck Institute (at CJH), Alemannia Judaica, statistik-des-holocaust.de (OK) for deportation lists.

### Romania / Moldova (Bessarabia)
- Bessarabia: JewishGen Romania-Moldova databases; National Archive of Moldova metrical books (FamilySearch films for some years).

## 5. Holocaust
| Resource | URL | Access | Use for |
|---|---|---|---|
| **Yad Vashem Central Database of Shoah Victims' Names** | https://yvng.yadvashem.org/ | OK | Pages of Testimony name parents, spouse, birthplace, and the submitter (a relative — contact lead!) |
| **Arolsen Archives** (ITS) | https://collections.arolsen-archives.org/ | OK | camp records, DP files, post-war emigration — millions of scans |
| USHMM Holocaust Survivors and Victims Database | https://www.ushmm.org/online/hsv/ | OK | lists, survivor registries |
| Statistik des Holocaust | https://www.statistik-des-holocaust.de/ | OK | German deportation transport lists |

## 6. Emigration and the diaspora
| Resource | URL | Access | Use for |
|---|---|---|---|
| Ellis Island / Statue of Liberty foundation | https://heritage.statueofliberty.org/ | OK | NY passenger manifests 1892–1957 (give town of origin, relative left behind, relative at destination) |
| US National Archives — immigration | https://www.archives.gov/research/immigration | OK | naturalization, passenger lists, A-files |
| AJHS (American Jewish Historical Society) | https://www.ajhs.org/ | OK | HIAS records, landsmanshaftn |
| JDC Archives | https://archives.jdc.org/ | browser | aid recipients, refugee lists |
| Israel: National Library (newspapers JPress, archives), Central Archives for the History of the Jewish People | https://www.nli.org.il/ | browser | Hebrew press, community archives (CAHJP holds Ukrainian/Russian community copies) |
| Israel State Archives / Mandate immigration files | search current URL | browser | aliyah files, naturalization in Mandate Palestine |

## 7. DNA (optional, complements documents — never replaces them)
- Autosomal tests (MyHeritage, Ancestry, FamilyTreeDNA https://www.familytreedna.com/, 23andMe) find cousins ~5 generations back.
- **Ashkenazi endogamy inflates shared cM**: a "2nd cousin" estimate is often 3rd–4th. Confirm with a document or a triangulated group.
- Y-DNA (FTDNA) follows the surname line — useful to test "are all bearers of the surname one family".
- Upload raw data to GEDmatch (https://www.gedmatch.com/) and MyHeritage for free extra matches.
- A DNA match is `[C]` until a paper trail connects the two trees.

## 8. Jewish-record specifics (read before searching)
- **Registration ≠ residence.** In the Russian Empire a Jew was registered in a *meshchane* or merchant society of a town
  (usually in the Pale of Settlement) and records/conscription lists are there, even if he lived in Moscow or St Petersburg.
  First task for each family: **find the town of registration** (it appears in every record: "Berdichev townsman", "мещанин г. X").
- Living outside the Pale (merchants of the 1st guild, university graduates, certain artisans, retired soldiers) required
  papers → police/residency files are a separate trail.
- Surnames were imposed 1787 (Austria), 1797–1812 (Prussia), 1804–1845 (Russian Empire), 1808 (France/Napoleonic lands);
  before that — "X son of Y". Surname search rarely works before ~1800–1830.
- Metrical books: Russian half (official) + Hebrew half (written by the rabbi, often has **the Hebrew names and fathers' names**
  the Russian half lacks). Hebrew half unreadable → ViewMate.
- Many records were lost (wars, fires). Before concluding "not there", check the **archive's inventory** for which years survive.
- Copies: metrical books were kept in two copies (community + provincial government). If one is lost, the other may survive in a different archive.

## 9. Logging
Every lookup, incl. empty: a line in `01_SOURCES/searched.md` — `date | source | what | years/pages covered | result`.

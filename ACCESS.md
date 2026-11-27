# Resources and how to access them

Every resource the original project used, plus extra Jewish, Russian, Israeli and Holocaust databases,
with **what access each needs** and **how Claude can reach it**.

**Reachability tested by script on 2026-11-27.** Sites change. If one fails, Claude records that in
`01_SOURCES/searched.md` and looks up the new address. It never guesses.

## Legend: how Claude gets in

| Code | Meaning | Who does what |
|---|---|---|
| **A** | **Direct.** Claude Code can fetch it from the terminal, no browser and no login. | Claude alone |
| **A\*** | **Direct with a trick.** Needs a browser User-Agent, an API or a special URL form (given in the Tips). | Claude alone |
| **B** | **Claude in Chrome.** The site blocks scripts (Cloudflare/JS) or needs a login. Claude works in *her* Chrome tab, with *her* login. | She logs in once; Claude searches |
| **C** | **Only she can do it.** Registration, CAPTCHA, payment, sending a letter, or a site that also blocks the extension. | Claude prepares the exact query or letter; she runs or sends it and pastes the result or a screenshot back |
| **geo** | No answer from outside Russia/Israel when tested. Many Russian state sites block foreign IPs. | Retry later, or have a local helper use it. Try the Wayback copy (see web.archive.org below) |

**Claude never** creates accounts, solves CAPTCHAs, pays or sends anything. Those are always **C**.
**Free login** means a free account she creates herself (about 5 minutes each). Create these early:
**JewishGen, FamilySearch, MyHeritage (free tier), Geni, IGRA, GenTeam.**

---

## 1. International Jewish genealogy

| Resource | URL | Gives | Account / cost | Claude |
|---|---|---|---|---|
| JewishGen Unified Search | https://www.jewishgen.org/databases/all/ | ~30M records: Russian Empire metrical books and revision lists, Poland, Galicia, burials | free login | B |
| JewishGen Ukraine / Belarus databases | https://www.jewishgen.org/databases/Ukraine/ · /Belarus/ | regional indexes: revision lists, box tax, voter lists | free login | B |
| JewishGen Holocaust database | https://www.jewishgen.org/databases/holocaust/ | 2M+ victim and survivor list entries | free login | B |
| **Deych database** (JewishGen) | via Unified Search, "Jewish Religious Personnel in the Russian Empire 1853–1854" | rabbis, cantors, community officials by town — in the original project it tied the surname to a town | free login. The page says "no login" but redirects to registration | B/C |
| JRI-Poland | https://www.jri-poland.org/ | index of Polish Jewish vital records, with links to scans | free; orders paid | A for search pages, B for results |
| JewishGen Family Finder | https://www.jewishgen.org/jgff/ | who else researches the same surname and town | free login | B |
| **ViewMate** | https://www.jewishgen.org/viewmate/ | volunteers translate Hebrew, Yiddish, Russian or Polish on your scan | free login | C (she posts; Claude prepares a crop of 500 KB or less, plus the text) |
| JewishGen image data | https://data.jewishgen.org/ | open page-by-page scans (e.g. 45 files of the Crimean archive's fond 142) | none | A |
| JewishGen Communities / Gazetteer | https://www.jewishgen.org/communities/ | spellings of a town's name, district, distances | none | A |
| KehilaLinks | https://kehilalinks.jewishgen.org/ | per-town pages: lists, photos, history | none | A |
| Yizkor books | https://www.jewishgen.org/yizkor/ | memorial books, translations, lists of the dead | none | A |
| JOWBR cemetery DB | https://www.jewishgen.org/databases/cemetery/ | gravestone photos and indexes | free login | B |
| IAJGS Cemetery Project | https://cdp.jewishgen.org/ | per-town cemetery info, alternate town names, Jewish population | none | A |
| **Genealogy Indexer** | https://www.genealogyindexer.org/ | full-text search of directories, yizkor books, military lists and address books (strong for the Russian Empire) | none | A\* — use a GET URL `/?term=<word>&scope=any&match=regular&sort=dist&collection=any&date=any&transliteration=none&search=Search` with a browser User-Agent. A plain script gets a Cloudflare 403; a POST returns an empty form |
| Avotaynu | https://www.avotaynu.com/ | Beider surname dictionaries (they list the districts where each surname was recorded), journal | books paid | A |
| Lipes database | https://www.lipesdatabase.com/ | Belarus/Lithuania indexes | **paid** (from about €20) | C |
| FamilySearch | https://www.familysearch.org/ | films of metrical books and revision lists for the Russian Empire, Poland and Ukraine; Research Wiki | free login | **C/B.** Its Incapsula firewall blocked both scripts and the extension in the original project, so she searched in her own browser. Try B; if blocked, Claude gives her the exact catalog path (Catalog → Places → country → province → town → Jewish records) and she pastes the results |
| MyHeritage | https://www.myheritage.com/research | trees, record matches, DNA | free tree; records paid | B |
| Geni | https://www.geni.com/ | shared world tree, projects per shtetl — `[C]` | free login | A to view, B to search |
| Ancestry | https://www.ancestry.com/ | US/UK immigration, naturalization, census | paid | B (blocks scripts) |
| JewAge | https://www.jewage.org/ | Russian-language trees and biographies — `[C]` | none | A\* — `scripts/jewage_fetch.py` gets past its Sucuri challenge |
| Wikimedia Commons | https://commons.wikimedia.org/ | **free scans of Ukrainian state archives' metrical books** | none | A — `scripts/commons_search.py` |
| Steve Morse tools | https://www.stevemorse.org/ | better search forms for Ellis Island and the US census; calendar and alphabet converters | none | A |
| Hebcal date converter | https://www.hebcal.com/converter | Hebrew ↔ civil dates | none | A |
| YIVO / Center for Jewish History | https://www.yivo.org/ · https://www.cjh.org/ | Eastern European archives, Leo Baeck Institute, AJHS | catalog free; copies on request | A, C to request |
| Jewish Virtual Library | https://www.jewishvirtuallibrary.org/ | community histories — `[C]` | none | A |

## 2. Russia, and Russian-language sources on Russian-Jewish families

| Resource | URL | Gives | Account / cost | Claude |
|---|---|---|---|---|
| **Yandex Archive search** | https://yandex.ru/archive/ | handwriting recognition over metrical books and revision lists. Search a name; open the image | none | A, but it shows a CAPTCHA after many queries → B. **OCR misreads surnames, so always read the image** |
| Moscow Central State Archive (ЦГА Москвы) | https://cgamos.ru/ | Moscow metrical books, personal files, guides | free; requests paid | geo/B (403 from outside) |
| Archives of Russia | https://rusarchives.ru/ · https://guides.rusarchives.ru/ | which archive holds which fond; fond guides (e.g. RGALI) | none | geo |
| RGALI (literature and art archive) | https://rgali.ru/ | personal fonds of writers, actors and artists — for creative-profession relatives | reading room / request | A for guide, C for request |
| **Elektronekrasovka** | https://electro.nekrasovka.ru/ | "Vsya Moskva" directories 1890s–1930s, Moscow newspapers, full text | none | A\* — full-text API `POST https://api.electro.nekrasovka.ru/api/search/books`; editions `api/editions?letter=…&type=newspaper` |
| National Electronic Library (НЭБ) | https://rusneb.ru/ | digitized books, directories, newspapers | none. Some items readable only in library reading rooms | A/B |
| Russian State Library digital (dlib) | https://dlib.rsl.ru/ | books, dissertations, archive inventories | the viewer needs JS; some items need the reading room | B |
| personalhistory.ru | https://personalhistory.ru/ | full texts of address-calendars and directories | none | A |
| CyberLeninka | https://cyberleninka.ru/ | academic articles (local history, Jewish communities) | none | A |
| Electronic Jewish Encyclopedia (ЭЕЭ / КЕЭ) | https://eleven.co.il/ | Russian-language Jewish encyclopedia: towns, people | none | A |
| Brockhaus–Efron Jewish Encyclopedia (ЕЭБЕ), 1908–13 | https://ru.wikisource.org/wiki/ЕЭБЕ | pre-revolution community articles, notable families | none | A |
| Russian Jewish Encyclopedia | https://www.rujen.ru/ | 20th-c. biographies — `[C]` | none | geo |
| Jewish.ru / Lechaim | https://www.jewish.ru/ · https://lechaim.ru/ | articles, memoirs — `[C]` | none | A |
| Sefer Center | https://www.sefer.ru/ | Jewish studies in Russian, oral history | none | A |
| Jewish Museum and Tolerance Center (Moscow) | https://www.jewish-museum.ru/ | archive, family-history programmes | contact | A, C to contact |
| Russian Holocaust Center | https://www.holocf.ru/ | Holocaust in the USSR: lists, research | none | B (403 to scripts) |
| **Jewish roots forum** | https://forum.j-roots.info/ | Russian-language Jewish genealogy forum: topics per surname and town, volunteers | **registration needed to search** | geo + C |
| VGD forum | https://forum.vgd.ru/ | Russian genealogy forum: per-surname and per-fond topics | free login to post | A to read, C to post |
| Wayback Machine | https://web.archive.org/ | copies of dead pages (old necropolis sites, archive PDFs) | none | A — `https://web.archive.org/web/2020*/<url>` |
| Google Books / Internet Archive | https://books.google.com/ · https://archive.org/ | directories, memoirs, old reference books | none | A |
| Russia in photos | https://russiainphoto.ru/ | dated, attributed historical photos | none | A |
| **Necropolis sites** | https://m-necropol.ru/ · https://moscow-tombs.ru/ · https://bozaboza.ru/ | gravestone photos (Moscow cemeteries) | none | A, or the Wayback copy |

### Russia: war and repression (often the only source of a patronymic and a family address)

| Resource | URL | Gives | Account / cost | Claude |
|---|---|---|---|---|
| **Pamyat Naroda** (WWII) | https://pamyat-naroda.ru/ | award sheets, call-up lists, loss reports, hospital records — next of kin with address | none | B (heavy JS; 401 to scripts). Download scans and read them |
| **OBD Memorial** (WWII losses) | https://obd-memorial.ru/ | killed or missing, POW cards | none (CAPTCHA at times) | A/B |
| Podvig Naroda (awards) | https://podvignaroda.ru/ | award documents | none | A/B |
| **poisk.re** | https://poisk.re/ | officers' card index (ЦАМО) and navy loss cards (ЦВМА), gave `[V]` records in the original project | none | A |
| Doroga Pamyati | https://1418museum.ru/ | WWII participants with document scans | none | A |
| Moy Polk (Immortal Regiment) | https://www.moypolk.ru/ | family-submitted stories and photos — `[C]` | none | A |
| Blavatnik Archive | https://www.blavatnikarchive.org/ | Soviet-Jewish WWII veterans: testimonies, letters, photos | none | A |
| WWI: Memory of the Heroes of the Great War | https://gwar.mil.ru/ | WWI service records, award cards, POW and casualty cards (Jewish soldiers and doctors) | none | geo → B from her browser |
| **Open List** | https://ru.openlist.wiki/ · https://ua.openlist.wiki/ | repression victims with file numbers and archive | none | A\* — plain requests get 403; works with a browser User-Agent and via `api.php` (`action=parse` / `opensearch`) |
| Memorial databases | https://base.memo.ru/ · https://lists.memo.ru/ | repression victims | none | geo (mirrors exist; search for them) |
| Vozvrashchennye imena | https://visz.nlr.ru/ | Leningrad repression books of memory | none | A |
| Bessmertny Barak | https://bessmertnybarak.ru/ | repression victims, family submissions — `[C]` | none | A |
| ZAGS (civil registry) | via the regional ZAGS / Gosuslugi | 20th-c. birth, marriage and death records | direct descendant + chain of certificates | C |

## 3. Ukraine (most of the Pale of Settlement is here)

| Resource | URL | Gives | Account / cost | Claude |
|---|---|---|---|---|
| State Archival Service portal | https://www.archives.gov.ua/ | links to all oblast archives | none | B (403) |
| Odessa regional archive (ДАОО) | https://archive.od.gov.ua/ | **scans on its own site** (metrical books of fond 39), alphabets; requests by e-mail | none; requests paid; **Law 316-VIII** files free | A, C for letters |
| Donetsk regional archive (ДАДоО) | https://dn.archives.gov.ua/ | registers of fonds before 1917 (PDF) | archive in occupied territory | 403 → fetch via Wayback (A) |
| Kyiv central archives (ЦДІАК, ЦДАВО) | https://cdiak.archives.gov.ua/ · https://tsdaea.archives.gov.ua/ | Kyiv/Volhynia/Podolia provincial records, emigration | none | B (Cloudflare) |
| genealogy-ua.com | https://genealogy-ua.com/ | volunteer lists (e.g. Jews of 19th-c. Odessa by letter) — `[C]` | none | A |
| Encyclopedia of Modern Ukraine | https://esu.com.ua/ | biographies — `[C]` | none | A |
| Ural regional library (an example of a regional e-library) | https://elib.uraic.ru/ | rare 19th-c. reference books as huge PDFs | none | A (large files, slow) |
| Crimean republican library | https://tavrida.crimealib.ru/ | Crimean periodicals and local history | none | geo |

## 4. Israel

| Resource | URL | Gives | Account / cost | Claude |
|---|---|---|---|---|
| **Yad Vashem Names Database** | https://yvng.yadvashem.org/ | 4.8M+ victims; **Pages of Testimony name parents, spouse, birthplace and the submitter** (a living relative to contact) | none; she can submit new pages | A |
| Yad Vashem deportation database | https://deportation.yadvashem.org/ | transports: route, date, list | none | A |
| Yad Vashem collections / photo archive | https://collections.yadvashem.org/ · https://photos.yadvashem.org/ | documents, photos, testimonies | none; copies on request | A, C to request |
| Yad Vashem main site ("Untold Stories" killing sites in the USSR, Righteous, archive requests) | https://www.yadvashem.org/ | murder sites per town, Soviet Extraordinary State Commission material | none | B (403 to scripts) |
| **Israel State Archives** | https://www.archives.gov.il/ | immigration and naturalization files, Mandate passports, **Hebraized name changes** | none | B (403) |
| Central Zionist Archives | https://www.zionistarchives.org.il/ | Jewish Agency immigration certificates and lists, personal files; search service | free search; copies paid | geo → B |
| National Library of Israel (+ JPress newspapers, ketubbot, CAHJP community archives) | https://www.nli.org.il/ | Hebrew and Yiddish press, community records copied from Ukraine, Russia and Poland | none | B (403) |
| ANU Museum of the Jewish People | https://www.anumuseum.org.il/ | family-names database, community pages, MyJewishStory trees | free login for trees | B (403) |
| Ghetto Fighters' House archive | https://www.gfh.org.il/ | Holocaust and ghetto archive, testimonies, photos | none | A |
| IGRA — Israel Genealogy Research Association | https://www.isragen.org.il/ | **indexed Israeli and Mandate records**: Palestine Gazette naturalizations and name changes, immigration, cemetery and school lists | free login for databases | B |
| Izkor (fallen IDF soldiers) | https://www.izkor.gov.il/ | biographies of fallen soldiers, parents' names | none | geo → B |
| Israeli burial societies (חברה קדישא) | search "חברה קדישא <city>" | most cities have an online grave search; the stone gives the father's name | none | B |
| BillionGraves | https://www.billiongraves.com/ | large Israel gravestone coverage | free | B (403) |

**Israel tip:** many immigrants Hebraized their surnames, e.g. Goldberg → Har-Zahav. The old name appears in the Palestine Gazette,
the Israel State Archives file and the Page of Testimony they submitted. Search both names.

## 5. Holocaust (beyond Yad Vashem)

| Resource | URL | Gives | Account / cost | Claude |
|---|---|---|---|---|
| **Arolsen Archives** | https://collections.arolsen-archives.org/ | camp records, DP files, post-war emigration, **millions of scans** | none; document requests free | A, C to request |
| USHMM Survivors and Victims DB | https://www.ushmm.org/online/hsv/ | lists, survivor registries | none | A |
| USHMM collections search | https://collections.ushmm.org/search/ | documents, Soviet commission (ChGK) files, oral histories | none; copies free or cheap | A |
| USC Shoah Foundation VHA | https://vha.usc.edu/ | 55,000 video testimonies, indexed by name and town | free account; part streams online, full archive at access sites | B |
| Fortunoff Archive (Yale) | https://fortunoff.library.yale.edu/ | video testimonies | free; access request per testimony | B/C |
| Bundesarchiv Gedenkbuch | https://www.bundesarchiv.de/gedenkbuch/ | Jewish victims from Germany | none | A |
| Statistik des Holocaust | https://www.statistik-des-holocaust.de/ | German deportation lists (scans) | none | A |
| Holocaust.cz | https://www.holocaust.cz/ | Terezín and Czech victims DB | none | A |
| Joods Monument | https://www.joodsmonument.nl/ | Dutch victims, family pages | none | A |
| Mémorial de la Shoah | https://www.memorialdelashoah.org/ | French victims, convoy lists | none | A |
| Yahad-In Unum map | https://www.yahadmap.org/ | mass-shooting sites in the former USSR, witness interviews | none | A |
| JDC Archives (+ names index) | https://archives.jdc.org/ · https://names.jdc.org/ | aid recipients, refugees, emigration cards | none | B (403) |

## 6. Other countries (brief; details in `.claude/skills/jewish-archives/SKILL.md`)

| Resource | URL | Account | Claude |
|---|---|---|---|
| Belarus archives | https://archives.gov.by/ | requests paid | A |
| LitvakSIG (Lithuania) | https://www.litvaksig.org/ | free; some files for donors | A/B |
| epaveldas (Lithuanian scans) | https://www.epaveldas.lt/ | none | A |
| Raduraksti (Latvian scans) | https://www.raduraksti.arhivi.lv/ | free login | B |
| Szukajwarchiwach (Polish State Archives scans) | https://szukajwarchiwach.gov.pl/ | none | B (403) |
| AGAD (Galicia) | https://agad.gov.pl/ | none | A |
| Gesher Galicia | https://www.geshergalicia.org/ | free; some data for members | A |
| GenTeam (Vienna, Austria-Hungary) | https://www.genteam.at/ | free login | B |
| Ellis Island / Statue of Liberty | https://heritage.statueofliberty.org/ | free login to view manifests | B |
| US National Archives (immigration) | https://www.archives.gov/research/immigration | none | A |
| DNA: GEDmatch, FamilyTreeDNA, MyHeritage, Ancestry, 23andMe | see SKILL.md §7 | accounts, kits paid | C (her data, her consent) |

---

## How a session with Claude in Chrome looks

1. She installs Claude in Chrome and logs into JewishGen, FamilySearch, MyHeritage and the rest in that Chrome profile.
2. She tells Claude: "search JewishGen Unified Search for <surname>, all variants, use my open Chrome".
3. Claude opens a new tab, runs the searches and copies the result rows into `03_DATA/namesakes.csv` and `01_SOURCES/searched.md`.
4. If a site shows a CAPTCHA or blocks the extension, Claude stops and asks her to do that step by hand, then continues from her screenshot or pasted text.
5. Claude never changes account settings, never buys anything, and never posts on her behalf unless she says so in that message.

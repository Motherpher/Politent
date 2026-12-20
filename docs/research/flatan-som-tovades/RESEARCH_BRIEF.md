# Politent — forskningsbrief: Flätan som tovades, en ny undersökning

**Status:** STAGED / författargranskning · 20 december 2026 · arbetsunderlag, ej ny rapport eller empiriskt resultat.

## 1. Uppdrag och historisk utgångspunkt

Den [arkiverade originalrapporten från 2025](README.md) dokumenterar ett tidigare analytiskt arbetssätt. Den ska inte redigeras till skenbar överensstämmelse med dagens modeller. Den nya rapporten blir ett självständigt forskningsarbete som prövar, utvecklar, korrigerar eller förkastar originalets utsagor mot både nya och äldre källor.

Preliminär arbetstitel: **Flätan som tovades — den svenska politikens ideologiska omformning i ett europeiskt, processuellt perspektiv: en Politent-analys**. Titel, synopsis, ambition, avgränsning och slutlig ToC fastställs av författaren efter käll- och metodrevision. Svenska som arbets- och rapportspråk föreslås i kontinuitet med originalet.

Utgångspunkt: originalets fyra sektorer (skola, arbetsmarknad, vård och socialtjänst), färgmetafor, historiska genealogier och reform-/narrativspår. Den nya studien ska inte förutsätta att dessa mekanismer har den effekt eller relativa betydelse som originalet argumenterar för.

## 2. Analysfrågor (prövbara, inte förhandsbesvarade)

1. **Genealogi:** Hur förändras partiers uttalade ideologi, faktiska politiska positioner och attribuerbara beslut över tid? När divergerar de och varför?
2. **Reform:** I vilken utsträckning genomfördes, bibehölls, modifierades eller återställdes reformer över regeringsskiften? Vilka konsekvenser kan faktiskt beläggas med en relevant utvärderingsdesign?
3. **Väljarlandskap:** Hur förändrades partitillhörighet, partisympatier, överlappande möjliga partival och observerade individuella väljarövergångar? Vilket samband har de med socioekonomiska och sociokulturella skiljelinjer?
4. **Europeisk relativ position:** Finns belägg för gemensamma men tidsmässigt asynkrona politiska förändringsförlopp, eller olika processer som endast ser likartade ut?
5. **Demokratisk öppenhet:** Hur förändras rättsstat, institutionell pluralism, medborgerligt utrymme och demokratisk öppenhet inom respektive land, oberoende av styrande partis familj? Finns empiriskt belagda vändpunkter?
6. **Kausal syntes:** Vilka mekanismer har stöd, vilka alternativ kan inte uteslutas och vilka av originalets påståenden saknar stöd?

## 3. Analysnivåer, modeller och evidens

| Nivå | Instrument eller ramverk | Produkt och vetenskaplig gräns |
|---|---|---|
| A — historisk genealogi | Originalrapport; PLGC.GSA; PLGC.HCG | Daterad identitet, självbeskrivning, extern position, partiattribuerad praktik och kontext; historiska enheter jämförs endast när metodiskt försvarbart |
| B — ideologisk och institutionell position | PLGC v3.0, PLGC.SE, Layer A/B | Tidsbundna partifamiljer/Pop/RadH/ExtH/Fac med dispositionsstatus; färger är **nominala**, inte numeriska avstånd eller demokratiindex |
| C — regeringsmakt | PLGC.Governance och dokumenterade mandat-/regeringsepisoder | Regeringsledare, koalition, stöd, händelsedatum; separat från partiers egen ideologi |
| D — reform och narrativ | Originalets dual-tandem som historisk hypotes; systematisk reform- och narrativkodning, process tracing | Förslag, beslut, implementering, reversering och effekter; partiprogram, propositioner, riksdagsbeslut och samtidiga uttalanden; alternativa förklaringar och dokumenterat motbevis |
| E — väljarlandskap | Politent 3.0: PID, PTV, consideration sets, tvåtröskelmodeller, överlapp, transitioner, Pedersen; latenta tillstånd endast efter validering | Skilj observation, estimerad potential och tolkning; inga individuella transitioner från enbart röstandelar |
| F — geografi och tid | Politent GIS, MRP där populationsram och data tillåter, rumsliga analyser, QGIS/PostGIS | Geografiska mönster med osäkerhet; ingen artificiell gemensam populationsfördelning, inget spridningskausalt påstående från rumslig korrelation |
| G — demokratisk öppenhet | Separata, källgranskade V-Dem- och CIVICUS-serier m.fl.; demokratisk återhämtning/episode research | Mät enskilda demokratidimensioner på sina egna tidsskalor; behåll mätlagg, indexdefinitioner och osäkerhet; gör inte regeringsfärg till demokratimått |
| H — fas- och pendelsyntes | Författarens *History’s Pendulum* som teoretisk hypotes; komparativ processanalys | Mandatbaserade processlinjer och separat öppenhetsdiagram/scatterplot; operationalisera fas, riktning, vändning innan jämförelse; pröva alternativa periodiseringar, inte determinism |
| I — kvalitetssäkring | Pius HARP/RefA, editorial protocol, käll- och påståenderegister, mänsklig sakgranskning; PIVE som kandidat för prövning av reformutfall där konstrukten faktiskt passar | Exakt ändringshistorik, dokumenterade urval, källstöd, motbevis, resultatskiljning, godkännandebeslut; ingen modell adderas bara för att den är tillgänglig |

### Befintlig modellauktoritet

- [Politent 3.0, canonical model](../../POLITENT_3.0_MODEL.md), [established component registry](../../ESTABLISHED_COMPONENTS.md), [validation and hypothesis programme](../../VALIDATION_AND_HYPOTHESES.md), [data and GIS architecture](../../DATA_AND_GIS_ARCHITECTURE.md).
- [PLGC v3.0 (development candidate, låst snapshot)](https://github.com/Motherpher/Politent/blob/549c25bea300a5c4609c42984f7190ee3d16e4b0/modules/plgc/V3_FRAMEWORK.md), [GSA](https://github.com/Motherpher/Politent/blob/549c25bea300a5c4609c42984f7190ee3d16e4b0/modules/plgc/GENEALOGICAL_GATE.md), [PLGC.SE](https://github.com/Motherpher/Politent/blob/549c25bea300a5c4609c42984f7190ee3d16e4b0/modules/plgc/sweden/README.md).
- [History’s Pendulum: Why the 2020s Look Like the 1930s](https://medium.com/@linus.fast/historys-pendulum-why-the-2020s-look-like-the-1930s-d2ea716e68b0) — författarens konceptuella artikel; originaltext och bibliografiska uppgifter kontrolleras vid RefA.
- PLGC ligger vid briefens upprättande på `develop/plgc-2.0-verification`; kandidaten är inte kanoniskt släppt eller fullständigt klassificerad. Den nationella registreringen och HARP RefA behöver slutföras enligt modulens egna grindar. Referenslänkar är versionerade, inte en implicit release.

## 4. Omfattning att låsa vid synopsis

- Svensk historisk bakgrund 1880–1990, alternativt längre historia för relevanta genealogier (Hattar/Mössor osv. endast på jämförbara historiska villkor).
- Svensk system- och reformanalys 1991–2026; aktualitetsdatum och täckning fastställs först efter tillgångskontroll.
- Europeisk mandat-/regeringsjämförelse 2000–2026; fall väljs före slutlig klassificering, med både likartade och kontrasterande förlopp. Sverige, Polen, Ungern, Belgien och Tyskland är kandidater, inte låsta urval eller redan bevisade fasplaceringar.
- Områden, reformdefinitioner, regeringsepisoder, index, tidsupplösning, datakällor, kodare, jämförbarhet, indikatorer och analysnivåer dokumenteras innan resultatproduktion.
- Kandidatkällor: valdata och parlamentens/regeringarnas primärkällor, SCB/Valmyndigheten, lämpliga enkät- och paneldata (t.ex. svenska valundersökningar/SOM där data och villkor tillåter), CHES/MARPOR, harmoniserad jämförande regeringsdata, demokrati- och civilsamhällesdata. Kontrollera tillgång, licens, år och konstrukter. Inga påhittade eller extrapolerade data.

## 5. Arbetsförlopp och grindar

| Fas | Leverans före nästa fas |
|---|---|
| 0 — Baslinjelås | Originalfil, hash och bibliografisk identitet; inventera samtliga påståenden, källor, tabeller/reformer och historiska perioder; skilj ursprunglig tes från belägg |
| 1 — Synopsis och mission | Problemformulering, forskningsfrågor, objekt, operationaliseringar, urvalsregler, insamling och kriterier för motbevis. Författarens godkännande |
| 2 — ToC v1 + käll-/metodaudit | RefA och full text per central källa; kartlägg teori, metod, alternativa förklaringar och källbrister; inventera tillgängliga Politent-komponenter mot estimand och datatillgång. Kontroll av svensk och internationell litteratur; inte bara stödjande forskning |
| 3 — ToC v2 och reviderad forskningsdesign | Claim–evidence-matris, reformregister, styr-/partiregister, jämförbarhet, urval, mätstrategi, datalicens och reproducerbarhetsprotokoll. Genomför två granskningsrundor; stäng eller dokumentera blockerare |
| 4 — Empirisk genomförandefas | Käll- och datainsamling, oberoende kodning och avvikelsejournal, frysta dataversioner, Politent- och PLGC-valideringsgrindar, baslinjer, alternativa specifikationer och osäkerhet. Ej rapportresultat innan data är granskade |
| 5 — Syntes och redaktionell granskning | Resultatskrivning mot fryst ToC, separat evidens/prövning/tolkning, reproducerbara figurer och tabeller, käll- och påståenderegister, HARP-referenser och oberoende sakgranskning. Författarens publiceringsbeslut |

Arbetsgången kan när författaren låser den brytas ned till en fullständig synopsis → mission → ToC → globala/svenska audits → reviderad ToC → empirisk analys → slutgranskning. Den här briefen ersätter inte Politents `project/WP_MANIFEST.yml` eller accepterar ett befintligt implementation-WP. Den nya rapporten ska anpassas till den nu tillgängliga verktygs- och modellportföljen, men inget resultat eller användning av en komponent får hävdas i förväg.

## 6. Föreslagen disposition — ej fastställd ToC

I. Inledning, forskningsfrågor och begrepp.  
II. Genealogi, tidigare forskning och teoribildning: partiomorientering, ideologisk förskjutning, normalisering, pendel och demokrati.  
III. Metodarkitektur, Politent/PLGC och dataproveniens.  
IV. Den svenska välfärdsstatens omformning: reformspår/narrativspår, fyra sektorer och styrstruktur.  
V. Partiers positioner och väljarlandskapets transformation (Sverige).  
VI. Komparativa europeiska regerings- och processlinjer.  
VII. Demokratisk öppenhet, återhämtning och konkurrerande fasförklaringar.  
VIII. Syntes, begränsningar, återprövning av den tidiga rapportens teser och vidare forskning.  
Bilagor: datakatalog, kodbok, reform- och partiregister, källrevision, osäkerhet, reproducerbara beräkningar.

## 7. Startlista för HARP RefA (ännu inte färdiga RefA-poster)

Dessa kandidater identifierades i den föregående litteraturdiskussionen. Varje original måste hämtas och läsas fullständigt, valideras och kopplas till exakt utsaga/locator innan användning; listan är inte en fullständig litteratursökning.

- Rydgren, J. and van der Meiden, S. (2019), 'The radical right and the end of Swedish exceptionalism', *European Political Science*, 18, pp. 439–455. https://doi.org/10.1057/s41304-018-0159-6
- Oskarson, M. and Demker, M. (2015), 'Room for Realignment: The Working-Class Sympathy for Sweden Democrats', *Government and Opposition*, 50(4), pp. 629–651. https://doi.org/10.1017/gov.2014.41
- Jungar, A.-C. (2022), 'Swedish Elections and the Mainstreaming of the Far Right', *Green European Journal* (expertanalys, ej tidskriftsartikel med sakkunniggranskning). https://www.greeneuropeanjournal.eu/swedish-elections-and-the-mainstreaming-of-the-far-right/
- Wagner, M. and Meyer, T. M. (2017), 'The Radical Right as Niche Parties? The Ideological Landscape of Party Systems in Western Europe, 1980–2014', *Political Studies*, 65, pp. 84–107. https://doi.org/10.1177/0032321716639065
- Berman, S. and Snegovaya, M. (2019), 'Populism and the Decline of Social Democracy', *Journal of Democracy*, 30(3), pp. 5–19. https://www.journalofdemocracy.org/articles/populism-and-the-decline-of-social-democracy/
- Krause, W., Cohen, D. and Abou-Chadi, T. (2023), 'Does Accommodation Work? Mainstream Party Strategies and the Success of Radical Right Parties', *Political Science Research and Methods*, 11(1), pp. 172–179. https://doi.org/10.1017/psrm.2022.8
- Bartle, J. and Allen, N. (2025), 'An unpredictable pendulum: UK electoral dynamics in the twenty-first century', *British Politics*, 20(3), pp. 339–362. https://doi.org/10.1057/s41293-025-00283-8
- Nord, M., Angiolillo, F., Lundstedt, M., Wiebrecht, F. and Lindberg, S. I. (2025), 'When autocratization is reversed: episodes of U-Turns since 1900', *Democratization*, 32(5), pp. 1136–1159. https://doi.org/10.1080/13510347.2024.2448742
- Tworzecki, H. (2025), 'Legislative Capture and Democratic Careening in Poland', *The ANNALS of the American Academy of Political and Social Science*. https://doi.org/10.1177/00027162241307748
- Brunkert, L. J., Puranen, B., Turska-Kawa, A. and Welzel, C. (2026), 'The democracy falling narrative: debunking stereotypes about democratic deconsolidation in the EU', *European Political Science Review*, 18(1), pp. 40–66. https://doi.org/10.1017/S1755773925100209 — viktig konkurrerande förklaringsansats.

## 8. När den nya rapporten kan anses vara genomförd

En ny rapport är inte färdig för att ett manus finns. Den ska innehålla spårbart underlag och daterade resultatskikt, ha passerat de relevanta modellernas egna grindar, redovisa även motsägande belägg, dokumentera restbegränsningar, samt skilja författarens tolkning från empiriska resultat. Till dess är detta en **staged research brief**, och originalet är bevarat på egna historiska villkor.

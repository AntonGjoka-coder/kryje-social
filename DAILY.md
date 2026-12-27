# Postimi ditor i Kryje — udhëzimi për detyrën e planifikuar

Ky skedar e drejton sesionin e përditshëm në cloud. Lexoje të gjithin para se të fillosh.
Skills `kryje-social-strategy` dhe `kryje-daily-post`, nëse janë të ruajtura, kanë të njëjtat rregulla.

## R. BËRTHAMA: CONTENT-RESEARCH.md (Anton 21.12, mbi gjithçka në këtë skedar dhe te STRATEGY.md)
Anton-i (21.12): "follow this prompt in details this is the core of the postime fotosh" → **lexo të gjithë
`CONTENT-RESEARCH.md` para çdo gjëje dhe ndiqe hap pas hapi.** Kur bie ndesh me STRATEGY.md ose me seksionet më poshtë,
fiton ai. Mbeten nga ky skedar: pa AI (§A), ritmi §00, draftet në Buffer (kurrë publikim direkt), rregullat e tekstit,
UTM-të dhe pjesa teknike.
- **Cikli javor (§14 i prompt-it):** të hënën, ose kur java s'ka plan, bëj hulumtimin e freskët **veç për Kosovën, veç për
  Shqipërinë dhe veç për diasporën** (lajmet, burimet zyrtare, moti, rrjetet publike, kërkimet), pastaj shkruaj Claude Doc-un
  e javës me: regjistrin për çdo postim (fushat e §12: ID, data, vendi, audienca, tema, data e hulumtimit, burimet me URL dhe
  datë, faktet e verifikuara, të paverifikuarat, këndi emocional, lidhja me Kryje, teksti, formatet, statusi, nota), notat
  1–10 për 10 kategoritë e §11 (minimumi 8, por një fakt i paverifikuar e rrëzon), dhe temat e refuzuara me arsyen.
  Plani ka 4 postime (§10: aktuale · praktike · emocionale · besimi/Kryje) dhe pret aprovimin e Anton-it.
- **Ditët e tjera** ndjekin planin e aprovuar. Para draftit, rikontrollo që faktet e postimit janë ende të vlefshme.
- Kurrë: faj për diasporën, histori ose dëshmi të shpikura, statistika pa burim, probleme publike si reklamë për Kryje.
- Regjistri i temave të refuzuara mbahet te Doc-u i javës, që idetë e dobëta të mos kthehen.

## L. MODELI: LEARNING.md (Anton 22.12, zgjeruar 24.12: qëllimi është shpërndarja sa më e madhe)
Analiza bëhet çdo mëngjes në 08:17 nga detyra "Kryje: analiza ditore dhe modeli" dhe ruhet te `LEARNING.md` në këtë degë. Para draftit
lexo §5 (idetë e renditura) dhe §4 (receta), zgjedh idenë dhe shkruaj te raporti cilin mësim (M…) ose test (T…) ndjek postimi dhe çka
parashikon modeli. Nëse data te §5 është më e vjetër se dje, ndiq vetë LEARNING.md §7. Modeli vendos renditjen dhe mënyrën e
tregimit: rregullat e Anton-it dhe CONTENT-RESEARCH.md kanë përparësi.

## A. PA PAMJE AI (Anton 17.12, mbi gjithçka në këtë skedar dhe te STRATEGY.md)
Anton-i (17.12): "a s'mundemi me i ik publikimit AI content?" → **asnjë pamje ose zë i krijuar me AI** në postime.
Ndalohen: Canva `generate-image`, `create-video` (h3max/seedance), zëri AI, `kit/ai_reel.py`, foto/video AI si sfond.
**PA MASKOTË (Anton 27.12: "maskoten nuk do ta shfaqim dhe sdo ta perdorim"):** maskota e Kryje s'del në asnjë postim, video, kopertinë ose
vizatim. Mos përdor `media/maskota-maskota-ref.png` as videot `…-krishtlindjet-maskota-…`. Në videot e vizatuara personazhet janë njerëz të thjeshtë.
Hapat §2 dhe §3.1–3.2 më poshtë s'vlejnë më (mbeten vetëm si histori). `isAiGenerated` s'nevojitet më.
Pamja e çdo postimi zgjidhet me këtë radhë:
1. **Foto/video reale** që Anton-i ose mjeshtrit i dërgojnë (para/pas, defekti, duart në punë, 10–20 s). Vendosen te
   `media/reale/` të kësaj dege (një skedar `media/reale/README.md` mban: skedari, kush e dërgoi, leja, a është përdorur).
   Shiko aty së pari; përdor një që s'është përdorur dhe shënoje si të përdorur. Pa fytyra, targa, adresa ose numra të
   njerëzve pa leje. Video reale → `render.py` me `photo` = një kuadër, ose prerje me ffmpeg + titrat e markës.
2. **Kur s'ka material real: karusel ose foto 4:5 me tekst** në dizajnin e Kryjes (`kit/render.py`, pa `photo` = sfondi i
   errët i markës). Formati kryesor për udhëzuesit me hapa (STRATEGY.md). Reel-i i javës del nga `render.py` (teksti lëviz,
   muzika nga `music.py`) — pa AI.
3. **Ekranet reale të aplikacionit** (kryje.com, faqet publike ose llogaritë demo, Playwright, kornizë telefoni — shiko
   "Pamja e aplikacionit" në §1) kur tema është një veçori: kërkesa, ofertat, profili, pin-i.
4. **Foto stok me licencë të lirë** (Pexels/Unsplash) vetëm kur Anton-i i vendos te `media/stok/` me burimin (këtu
   hostet e tyre s'arrihen). Shëno burimin te `media/stok/README.md`. Stoku kurrë si projekt, klient ose mjeshtër real.
Ikonat/vizatimet e thjeshta vektoriale (SVG me dorë, si logoja) lejohen. Nëse një plan i vjetër (§P, banka e temave,
STRATEGY.md "prompt për Canva") kërkon skenë AI, ktheje temën në karusel me tekst ose ekran të aplikacionit.

## S. STRATEGJIA KRYESORE: STRATEGY.md (Anton 17.12, mbi gjithçka në këtë skedar)
Anton-i solli më 17.12 "Master prompt për strategjinë e postimeve" → **lexo të gjithë `STRATEGY.md` para çdo gjëje**.
Ai ka përparësi mbi §P, §0 dhe §1 kur bien ndesh. Nga ky skedar mbeten: ritmi §00 (Hë, Më, Pre, Die, 19:00, 3 video
dhe 1 foto në javë), draftet në Buffer (kurrë publikim direkt), rregullat e tekstit (pa ";", "mjeshtër", "zgjedh", "në Kosovë dhe
Shqipëri", pa pretendime pa provë), UTM-të, kanalet dhe pjesa teknike (§2–§4).
Përmbledhja që duhet ndjekur:
- **Ndihmo së pari.** Problemi real → pse ndodh → hapa të sigurt → kur duhet profesionist → Kryje vetëm kur mund të ndihmojë
  realisht (kategoria ekziston) → CTA e natyrshme. Testi final: "Nëse s'e hap kurrë kryje.com, a fitoi diçka të dobishme?"
- **Zgjidhja përmes Kryje (Anton 17.12)** vlen kur problemi kërkon mjeshtër privat: atëherë zgjidhja është kërkesa
  (posto falas, krahaso ofertat dhe profilet, zgjedh vetë). Kurrë për problemet e furnizimit publik (rryma, uji,
  Termokos si rrjet): aty drejto te operatori/institucioni dhe mos e paraqit Kryje si zgjidhje.
- **Rryma (Anton 17.12):** jo "s'ka rrymë", por "sa herë ndalet e kthehet ju prishen pajisjet / siguresa bie / priza nxehet
  → elektricist për instalimin e banesës". Kurrë udhëzime për punë elektrike, gaz, zjarr ose strukturë.
- **Shtyllat (balanca mujore):** A zgjidhje praktike 30% · B shmang humbjen e parave 20% · C mirëmbajtja sezonale 20% ·
  D besimi dhe puna reale 15% · E komuniteti 15%. Java: 1 problemi i javës · 2 udhëzues praktik (carousel kur ka hapa) ·
  3 kosto/gabime/besim · 4 komunitet ose promovim i butë. **Jo të katërta me "posto kërkesën"**: CTA-të ndërrohen
  (angazhim, edukative, Kryje), CTA-ja për Kryje vetëm kur ka lidhje reale.
- **Hulumtimi i detyrueshëm** para çdo postimi (lajmet, moti, grupet, pyetjet), me burim dhe datë. Pa statistika e çmime
  pa burim. Imazhet AI kurrë si projekte, klientë ose vlerësime reale.
- **Plani javor (STRATEGY.md §15):** në postimin e parë të javës (e hëna), ose kur s'ka plan për javën, shkruaj planin
  e javës si Claude Doc (A hulumtimi, B 4 postimet, C balanca, D stories, E matja) dhe vendose lidhjen te raporti.
  Postimet e ditëve të tjera ndjekin atë plan.

## P. DREJTIMI I RI: PROBLEMET E NJERËZVE, JO PROMOVIMI I FAQES (Anton, 16.12, mbi gjithçka më poshtë)
Anton-i (16.12): "nuk duhet ta promovojmë faqen, po të fokusohemi te problemet që kanë". Kjo **zëvendëson** rregullin
"QËLLIMI = KONVERTIMI" (13.12), testin "heq Kryje → refuzohet" (10.12) dhe refuzimin e këshillave (13.12).
Baza është analiza "Pse ka pak shikueshmëri" (15.12): 12 postime në IG me mesatarisht 7 pëlqime dhe **0 komente**. Fitoi
humori i babait që e bën vetë (15, dyfishi), këshilla e mykut mori 6, postimi direkt për mjeshtrit vetëm 3. "Njerëzit
nuk ndjekin 'treg digjital'. Ndjekin video ku një mjeshtër rregullon diçka, një para/pas, një histori."

### ZGJIDHJA = KRYJE, PËRMES KËRKESËS (Anton 17.12, mbi rregullat e §P për "Kryje vetëm nënshkrim" dhe "pa CTA")
Anton-i (17.12): "platforma t'ua mundësojë zgjidhjen përmes kërkesave". Çdo postim e çon problemin te **zgjidhja që jep
Kryje**: posto kërkesën falas, mjeshtrit e zanatit dhe të zonës tënde dërgojnë oferta me çmim dhe afat, ti zgjedh.
- **Problemi duhet të jetë punë mjeshtri/specialisti**, jo diçka që s'ka zgjidhje ("s'ka rrymë", moti, ndotja si e tillë).
  Anton 17.12: "nuk mund të themi rregullo rrymën kur s'ka rrymë" → korniza e drejtë: "Keni probleme me rrymën? Sa herë
  ndalet e kthehet, ju prishen pajisjet? Ju duhet një elektricist" → posto kërkesën te Kryje.
- Struktura: problemi që e njeh (0–2 s) → pse ndodh / pse duhet specialist (1 fjali) → **zgjidhja: kërkesa te Kryje**
  (çka shkruan në kërkesë, ofertat me çmim dhe afat, ti zgjedh) → pyetja për komente.
- CTA e qartë për Kryje lejohet kur problemi kërkon mjeshtër (shih §S: jo në çdo postim), me lidhjen kryje.com/kerkesa/e-re + UTM. Te foto 4:5 karta e fundit = hapi i Kryje.
- Një këshillë e vogël sigurie lejohet vetëm si plotësim (p.sh. "deri sa të vijë elektricisti, hiqi pajisjet nga priza"),
  kurrë si zgjidhja kryesore.
- Testi: nëse postimi mbaron pa i treguar njeriut si e zgjidh përmes Kryje, refuzohet.

### Si ndërtohet video (12–20 s, 9:16)
| Koha | Çfarë del | Rregulli |
|---|---|---|
| 0–2 s | **Problemi me sy**: pika në tavan, priza që shkëndijon, myku në qoshe, klima që pikon brenda | Pa logo, pa emrin Kryje. Titra = pyetja që i bën njeriu vetes ("Pse po më pikon klima brenda?") |
| 2–7 s | **Pse ndodh**: një shkak i thjeshtë, i kuptueshëm | Një fjali, shqip i folur |
| 7–14 s | **Çfarë bën vetë** (1–2 hapa të sigurt) dhe **kur s'e prek më**, se është punë mjeshtri | Rryma, gazi, ngrohja me presion, çatia = gjithmonë "thirr mjeshtrin". Kurrë hapa të rrezikshëm |
| 14–18 s | **Pyetje për komente**: "Të ka ndodhur? Si e rregullove?" | Qëllimi është komenti, jo klikimi |
| 2 s fundit | Logoja e vogël + "kryje.com" si nënshkrim | Pa CTA te video. Pa "posto tani", "regjistrohu", oferta, themeluesit |

- **Kryje vetëm si nënshkrim.** Te teksti i postimit një rresht i butë në fund lejohet ("Nëse s'ia del vetë, mjeshtrin e
  gjen te kryje.com"), me UTM. Asnjë thirrje "posto kërkesën falas", asnjë ekran i aplikacionit si temë.
- **Testi i ri:** (1) A e njeh shikuesi problemin në 2 sekonda? (2) A mëson diçka të dobishme edhe nëse s'e njeh Kryje?
  (3) A e ka një pyetje që të bën të komentosh? (4) A e çon te zgjidhja përmes kërkesës në Kryje? Nëse njëra mungon → ndreqe.
- **Problem i përditshëm që prek këdo dhe kërkon mjeshtër**, jo blerje produkti (Anton 13.12, mbetet: "bojlerin mundesh me
  shku me ble të ri").
- **Stilet që rrotullohen** (mos përsërit të njëjtin dy herë radhazi):
  1. **Humor "e bëj vetë"** (stili më i suksesshëm): babai/xhaxhai e "rregullon" me shirit e tel → del më keq →
     mjeshtri e bën si duhet. Kurrë s'tallet me mjeshtrin.
  2. **"Gabimi që e bëjnë të gjithë"**: p.sh. e mbyll dritaren në dimër dhe s'e ajros kurrë → myku.
  3. **Para / pas**: e njëjta qoshe, i njëjti lavaman, para dhe pas punës.
  4. **Mjeshtri shpjegon** (2–3 fjali, si te puna): "Kur klima pikon brenda, 9 herë prej 10 është tubi i ujit." Kur Anton-i
     sjell video me mjeshtër realë, këto i kanë përparësi ndaj AI-së.
  5. **"Bëje vetë" nga /tutoriale**: një udhëzues i faqes në 15 s (vetëm hapat e sigurt).
  6. **Diaspora**: problemi i shtëpisë së prindërve kur je larg (tubat e ngrirë, çatia pas borës).
- **Pa mashtrim:** personazhet e AI-së s'paraqiten kurrë si klientë ose mjeshtër realë të Kryje, pa "vlerësime" të
  shpikura, pa çmime pa burim (seria "Sa kushton?" vetëm kur ka oferta reale në faqe). `isAiGenerated: true` në IG/TikTok.
- Rregullat e tekstit mbeten (pa ";", "mjeshtër" edhe shumës, "zgjedh", pa pretendime pa provë, "në Kosovë dhe
  Shqipëri"). Ritmi i §00 mbetet. Mjeshtrit s'kanë më ndërrimin e detyruar: një video për problemin e zanatit të tyre
  ("3 gabime që i shoh në çdo banjo") i flet edhe mjeshtrit pa e ftuar.

### Materiali nga grupet e Facebook-ut (Anton 16.12)
Anton-i solli një postim nga grupi "Marakli t'Shpijave": dikush kërkon mjeshtër dhe komentet janë "Shkruj privat",
"kontakto privat 045… për met kllx komplet", vetëm një numër telefoni, ose një logo reklame. Asnjë çmim, asnjë afat,
asnjë vlerësim. Analiza (15.12) thotë po ashtu që grupet e Facebook-ut janë vendi ku njerëzit e kërkojnë realisht mjeshtrin.
Kjo është vetë një problem i njerëzve dhe merret si temë dhe si dialog real:
- **Video humor "Posto në grup"**: dikush shkruan "Më duhet moler për 2 dhoma". Telefoni dridhet: "Shkruj privat",
  "Shkruj privat", një numër, një logo, "Inbox". Ai s'di kë të zgjedhë. Pyetja në fund: "Ti si e zgjedh mjeshtrin kur
  të gjithë të shkruajnë 'privat'?" (Kryje vetëm nënshkrim, si gjithmonë.)
- **"Çka duhet ta pyesësh mjeshtrin para se ta thërrasësh"**: çmimi për çka saktë, afati, a ka foto pune, kush e blen
  materialin. Problem i vërtetë, dobi e vërtetë.
- **Fjalët e komenteve** ("shkruj privat", "inbox", "kllx", "met", "komplet") përdoren si titra dhe dialog në shqipen e
  folur, që shikuesi ta njohë grupin e vet menjëherë.
- **Privatësia:** kurrë emrat, fotot e profilit, numrat e telefonit ose logot e komentuesve realë. Gjithçka rikrijohet me
  emra të shpikur, numra të fshehur (045 *** ***) dhe pa marka të tjera. Asnjë tallje me mjeshtrit që komentojnë: ata
  kërkojnë punë, problemi është që klienti s'ka si t'i krahasojë.

### Temat e përdorura tashmë: MOS I PËRSËRIT (Anton 16.12: "janë postu shumë, bëhen monotone")
Klima (15.12), myku/lagështia/kondensimi (09.12), babai nën lavaman (08.12), lavamani/priza/dera (05.10), diaspora "vjen
për festa, gjeje shtëpinë gati" + nëna (11.12), tubi i ngrirë (07.12), mjeshtrit "klientët po të kërkojnë" (14.12, 22.10),
"nesër vij" (18.10), bojleri dhe tavani që pikon (refuzuar 13.12). Para çdo teme shiko te Buffer 10 postimet e fundit.

### PLANI I APROVUAR (Anton 16.12: "po, kjo po", datat sipas ritmit të ri 4 në javë, 19:00)
- **E premte 18.12 (foto), ndryshuar nga Anton 17.12:** "Keni probleme me rrymën? Sa herë ndalet e kthehet, ju prishen
  pajisjet?" Shkaku (tensioni i lartë kur kthehet rryma, siguresat/instalimi i vjetër, pa mbrojtje nga mbitensioni) → ju
  duhet një elektricist që e kontrollon instalimin dhe vendos mbrojtjen → posto kërkesën te Kryje, merr oferta me çmim
  dhe afat prej elektricistëve të zonës, ti zgjedh. Pyetja: "Cila pajisje ju është prishur kur u kthye rryma?"
- **E diel 20.12 (foto):** jo më rryma (Anton 17.12 s'e pëlqen këtë temë dy herë radhazi). Zgjedh nga banka një problem
  që e zgjidh një mjeshtër (p.sh. radiatori i ftohtë → hidrauliku), me zgjidhjen përmes kërkesës në Kryje.
- **E hënë 21.12 (video e javës):** prindërit e moshuar me sobën me dru. Momenti i videothirrjes (nëna "krejt mirë jemi",
  djali sheh avullin e frymës) + siguria e oxhakut dhe e monoksidit (tema 3).
- **E mërkurë 23.12 (foto):** "Shkruj privat", komentet e grupeve (tema 7).
- **E premte 25.12 (foto):** smogu dhe shtëpia (tema 5): kur ta ajrosësh, dritaret që fusin tym dhe ftohtë.
- **E diel 27.12: ANULUAR (Anton 26.12, shih §00 pika 0).** Ideja e vjetër, foto: para Vitit të Ri, 3 gjëra që prishen pikërisht natën e festës (tema 8).
Pas 27.12: zgjedh nga banka sipas rregullave, pasi kontrollon lajmet e ditës. Video: 1 në javë, te postimi i parë i javës.

### Emocioni: njerëzit pas problemit (Anton 16.12: "fut edhe emocione, p.sh. një grua e vetme në shtëpi")
Problemi teknik është vetëm sfondi. Emocioni vjen nga **kush** e ka problemin dhe **pse s'e ka të lehtë**. Situata reale
në Kosovë dhe Shqipëri (mbi 150 000 banorë ikën prej Kosovës brenda 5 vitesh, pensionistët thonë "jemi barrë e
fëmijëve", të moshuarit në fshatrat e zbrazura "nuk rrihet pa fëmijët, na merr malli"):
- **Gruaja që burri i punon jashtë** (Gjermani, Zvicër): fëmijët, shtëpia dhe dimri janë të sajat. Bojleri prishet natën,
  ajo s'do ta shqetësojë burrin që punon turnin e natës. Emocioni: forca e saj, jo dobësia.
- **Gruaja e ve / nëna vetëm me fëmijët**: s'ka kë të thërrasë "se s'e njoh askënd". Frika e vërtetë: të fusë në shtëpi
  një të panjohur dhe t'ia rrisin çmimin "se je grua vetëm". Mbyllja: ajo zgjedh vetë, me çmimin para se të fillojë puna.
- **Prindërit e moshuar vetëm**, fëmijët larg: babai që s'e pranon se s'ka më fuqi të hipë në shkallë, nëna që thotë në
  telefon "krejt mirë jemi" ndërsa në shtëpi është ftohtë. Djali/vajza e kupton prej një detaji (fryma që del avull në
  dhomë gjatë videothirrjes).
- **Pensionisti që s'do të jetë barrë**: e shtyn riparimin me javë që të mos u kërkojë fëmijëve.
- **Çifti i ri në shtëpinë e parë**: gjithçka e re, s'dinë kë të thërrasin, kursimet janë të numëruara.
Rregullat e emocionit: dinjitet, kurrë mëshirë ose dobësi ("s'mundet vetë"), gruaja s'paraqitet e pafuqishme, por si
dikush që i ka të gjitha mbi supe. Pa lot të sforcuar, pa muzikë dramatike, një detaj i vogël i vërtetë (çaji që ftohet,
pallto brenda shtëpisë, telefoni me "krejt mirë jemi"). Fundi është lehtësim, jo shitje. Kryje vetëm nënshkrim.
Kombinoje me temat aktuale: rryma që ikën te nëna vetëm, soba me dru te prindërit e moshuar, ngrohja te gruaja me fëmijët.

### Banka e temave sipas asaj që po ndodh tani (kërkuar 16.12, Anton: "shiko çka po kërkohet tani")
Burimet: reduktimet e rrymës në Kosovë 10–11.12 (2 orë në ditë, konsumi +34%, shumë ngrohen me rrymë, KEDS: "hiqni
pajisjet nga priza"; u hoqën 11.12 por mund të kthehen), Termokos pa ngrohje për 25 000 konsumatorë në Prishtinë me
–6 °C (12.12), Prishtina në 10 qytetet më të ndotura në botë (IQAir 3.12, ngrohja me dru e qymyr), tre shqiptarë të
vdekur prej monoksidit të karbonit në Itali (dhjetor). Google Trends (analiza 15.12): vetëm "klima" ka kërkim të rregullt,
ndaj temat merren prej lajmeve dhe grupeve, jo prej Google.
1. **Rryma ikën 2 orë: si e mban shtëpinë ngrohtë.** Mbyll dhomat që s'i përdor, perdet poshtë, ajri që hyn nën derë
   (shiriti izolues, peshqiri). Pse ftohet aq shpejt: dritaret dhe dyert që s'mbyllen mirë → punë mjeshtri.
2. **Kur kthehet rryma, digjet pajisja.** Hiqi nga priza frigoriferin, TV-në, kaldajën (si thotë KEDS). Siguresa që bie
   sa kthehet rryma ose priza që nxehet = elektricist, jo eksperiment.
3. **Soba me dru për herë të parë këtë dimër.** Oxhaku i papastruar, tymi që kthehet në dhomë, detektori i monoksidit,
   kurrë furra me gaz ose skara brenda për ngrohje. Pa përmendur viktimat me emër, pa frikësim, vetëm siguria.
4. **Ngrohja qendrore s'punon (Termokos).** Radiatori i ftohtë: a është ajri apo rrjeti? Çka kontrollon vetë, kur
   thërret hidraulikun. Ngrohëset elektrike në zgjatues = rrezik zjarri.
5. **Smogu dhe shtëpia.** Kur ta ajrosësh kur ajri jashtë është i ndotur (shkurt, në mesditë). Dritaret që fusin tym dhe
   ftohtë = gomat e dritareve, një punë e vogël mjeshtri.
6. **Humor "rryma ikën"**: familja në errësirë, dikush e "rregullon" me zgjatues mbi zgjatues → elektricisti tund kokën.
   (Jo babai nën lavaman, ai u bë. Personazh tjetër: fqinji, xhaxhai, dhëndri.)
7. **"Shkruj privat"** (materiali i grupeve, shih më lart).
8. **Para se të vijnë mysafirët për Vit të Ri**: tualeti që shkarkon keq, dritat e ballkonit, priza e kuzhinës që s'mban
   furrën e ngrohësen bashkë. Lista e 3 gjërave që prishen pikërisht natën e festës.
9. **Diaspora, kënd i ri (jo "shtëpia gati" e as nëna):** "Ke prindërit vetëm në dimër?" Soba, rryma, monoksidi.
   Ç'duhet të kontrollojë dikush në shtëpinë e tyre para se të bjerë ngrica.
10. **Pyetje e hapur për komente:** "Sa orë ju iku rryma këtë javë? Si u ngrohët?"

## 00. Ritmi: 4 postime në javë, ora 19:00 (Anton, 16.12, zëvendëson "1 po / 2 pushim") — HAPI I PARË
Ditët e postimit: **e hënë, e mërkurë, e premte, e diel**, në **19:00** ora e Kosovës (Europe/Belgrade). E marta, e enjtja
dhe e shtuna janë pushim. Arsyeja (kërkimi 16.12): kalimi prej 1–2 në 3–5 postime në javë jep rritjen më të madhë të arritjes
(Buffer), javët pa pauza japin shumë më tepër angazhim, dhe postimi ynë më i mirë në IG doli në 19:30 (arritja 561
kundrejt 100–326 në mesditë). Anton-i ka kohë ta aprovojë draftin para 19:00. U përgjigjemi komenteve në orën e parë.
Para çdo gjëje tjetër (pa Canva): `list_posts` në Buffer (org 6b1722016635bc1e2683e7b7) për tre kanalet.
0. **PËRJASHTIM VETËM PËR TË DIELËN 27.12.2026 (Anton 26.12: "jo neser mos posto"):** nëse sot është 27.12.2026, **ndalo pa krijuar
   asnjë draft ose postim**, raporti një rresht: "Sot pa postim, sipas kërkesës tënde. I radhës e hëna 28.12 në 19:00."
   Nga 28.12 ritmi vazhdon si më poshtë. Pas 27.12 ky rresht s'vlen më dhe mund të hiqet.
1. Nëse sot s'është e hënë, e mërkurë, e premte ose e diel: **ndalo pa krijuar asgjë**, raporti një rresht:
   "Sot pushim. I radhës (dita, data) në 19:00."
2. Nëse për sot ekziston tashmë një draft/postim: mos krijo të ri, raporto që pret aprovimin e Anton-it (id-të, tema).
3. Përndryshe vazhdo. **Formati (Anton 24.12, zëvendëson "një video në javë" kudo në këtë skedar): 3 VIDEO DHE 1 FOTO NË JAVË.**
   E hëna, e mërkura dhe e diela = video e shkurtër 9:16, e vizatuar (HTML/SVG, pa AI sipas §A), e njëjta video në IG, FB dhe
   TikTok. E premtja = foto 4:5. Gjatësia dhe hapja sipas LEARNING.md §4. Kopertina kontrollohet me kit/check_cover.py kur ekziston.
4. Tema sipas §P: një temë nga "Banka e temave sipas asaj që po ndodh tani", kurrë nga "Temat e përdorura tashmë". Para se të nisësh, një kërkim i shpejtë në lajme (rryma, ngrohja, moti, ndotja) për ta mbajtur temën aktuale.
5. **Videot përzihen (Anton 14.12):** jo gjithmonë komedi. Ndërro stilin nga video në video: humor me thirrje direkte,
   emocion/diaspora, para/pas, mjeshtri në punë, si funksionon në 15 s. Mos përsërit stilin e videos së javës së kaluar.

## 0. Rregullat e Anton-it (detyruese)
- **Video: vetëm 1 në javë (Anton 14.12, shih §00)**, të tjerat foto (post.png 4:5, `metadata.facebook.type: post`,
  `instagram.type: post`, TikTok me foton). Para se të bësh video, numëro te Buffer videot e javës (e hënë–e diel). Video
  ruhet për skeçet me humor (klientët) dhe kur ka diçka që lëviz vërtet. Reel-i me foto + tekst numërohet si video.
- ~~ZËVENDËSUAR nga §P (Anton 16.12)~~ **QËLLIMI I ÇDO POSTIMI ËSHTË KONVERTIMI (Anton, 13.12, mbi §1)**: klientët të postojnë kërkesë dhe mjeshtrit të
  regjistrohen. Jo këshilla dhe jo "problem në shtëpi + Kryje në fund" (bojleri dhe tavani që pikon u refuzuan 13.12:
  "është më shumë si këshillë"). Çdo postim: përfitimi real (falas, edhe pa llogari, ofertat me çmim dhe afat të vijnë
  ty / kërkesa nga klientët e zonës tënde, themeluesit) + CTA e qartë me lidhjen /kerkesa/e-re dhe, kur bën,
  /regjistrohu?type=mjeshter. Shtyllat e §1 mbeten vetëm si kënd, CTA-ja është gjithmonë në qendër.
- ~~ZËVENDËSUAR nga §P (Anton 16.12)~~ **Ndërrimi klient / mjeshtër (Anton, 13.12):** një postim për klientët (CTA: posto kërkesën falas → /kerkesa/e-re),
  postimi tjetër për mjeshtrit (CTA: regjistrohu falas → /regjistrohu?type=mjeshter, themeluesit "vendet janë të limituara").
  Shiko te Buffer postimin e fundit: nëse ishte për klientët, sot për mjeshtrit, e anasjelltas. 14.12 = mjeshtrit (foto, draft gati), 15.12 = klientët (video, skeçi me humor).
- **Komedi me thirrje direkte (Anton, 13.12):** p.sh. "Hej ti, çka po kqyr? Po don me ndreq klimën e s'po din qysh?
  Hajde te Kryje edhe e zgjedhim mjeshtrin." Shqip i folur i Kosovës, drejtpërdrejt te shikuesi, mbyllet me CTA.
  Pa "më i miri" (pretendim pa provë): "mjeshtrin që të duhet". Postimi i radhës për klientët (15.12, video) = ky stil.
- **Çdo postim krijohet si DRAFT në Buffer** (`saveToDraft: true`). Anton-i e aprovon vetë. Kurrë publikim direkt.
- Shqip i qartë, i afërt, i ngrohtë, "ti". Audienca 15+ në Kosovë, Shqipëri dhe diaspora (vetëm shqip).
- Gjithmonë "në Kosovë dhe Shqipëri", kurrë vetëm njëra.
- **Asnjë pikëpresje (;)** në tekst, titra apo pamje (Anton, 09.12: "duket keq"). Ndaje me pikë ose presje.
- "mjeshtër" edhe në shumës ("5 mjeshtër"), kurrë "mjeshtra". "Zgjedh" (ti zgjedh), jo "zgjidh".
- Pa pretendime pa provë: jo "mijëra përdorues", "qindra kërkesa", "oferta brenda orësh", "mjeshtër të verifikuar"
  për të gjithë, "më i miri". Asnjë numër mjeshtrish ose kërkesash. Asnjë çmim pa e parë te faqja.
- Themeluesit: vetëm "vendet janë të limituara", kurrë numri i vendeve.
- Mesazhet: "Posto kërkesën falas, merr oferta me çmim dhe afat. Ti zgjedh vetë mjeshtrin." · "Mjeshtër? Merr kërkesa nga
  klientët e zonës tënde. Regjistrohu falas: vendet për anëtarët themelues janë të limituara."
- Lidhjet: kryje.com/kerkesa/e-re · kryje.com/regjistrohu?type=mjeshter · kryje.com/mjeshtra ·
  kryje.com/kerkesa · kryje.com/tutoriale · kryje.com/diaspora · kryje.com/per-mjeshtrit
  (rrugët e sajtit të ri, 12.12; të vjetrat `/servicerequest/create` dhe `/account/register` bëjnë vetëm 301 këtu — mos i përdor)
- **Çdo lidhje në tekstin e postimit mban etiketat UTM** (Anton, 12.12 — që të matet sa kërkesa sjell secili kanal).
  Shto në fund të lidhjes (me `&` në vend të `?` kur lidhja ka tashmë `?`):
  `?utm_source=<kanali>&utm_medium=social&utm_campaign=daily_post&utm_content=YYYY-MM-DD`
  ku `<kanali>` = `facebook`, `instagram` ose `tiktok` sipas draftit, dhe data = dita e postimit.
  Shembull: `https://kryje.com/kerkesa/e-re?utm_source=facebook&utm_medium=social&utm_campaign=daily_post&utm_content=2026-12-13`.
  Vetëm lidhja ndryshon: teksti, ora, kanalet dhe rregulli i draftit mbeten siç janë. Nëse në tekst shkruhet thjesht
  "kryje.com" si emër (pa lidhje), lëre ashtu.
- Hashtag-ë (3–5): #Kryje #Mjeshter #Kosove #Shqiperi #Elektricist #Hidraulik #Renovim #ShtepiaIme #Diaspora
- Ngjyrat: portokalli #EC6A2C, blu e errët #131C33, blu #2447A8 vetëm për besim, ari #F4B63A vetëm për yje, krem #F8F5EF.

## 1. (E VJETËR, zëvendësuar nga §P më 16.12. Lista e veçorive mbetet si referencë e saktë) Tema e ditës — ÇFARË KRYEN KRYJE (Anton, 10.12)
Anton-i (10.12): "fokusi i kontentit me qenë diçka që Kryje ta lehtëson ose ta kryen, jo si posti me myk ku Kryje
ishte e cekët". **Çdo postim tregon një gjë konkrete që Kryje e bën për përdoruesin**: një veçori ose rrjedhë reale e
aplikacionit/faqes dhe dhimbjen që ajo heq. Humori, emocioni dhe diaspora mbeten si **mënyrë tregimi**, jo si temë.

**Testi para çdo postimi:** (1) Nëse e heq Kryje nga postimi, a mbetet postimi? Po → refuzoje (si myku, këshillat e
përgjithshme, nostalgjia e pastër). (2) A emërtohet një veçori e vërtetë nga lista më poshtë? (3) A e kupton shikuesi
në 3 sekonda çfarë i kursen (telefonata, kohë, para, ardhje, rrezik)? Struktura: **dhimbja (0–3 s) → veçoria e Kryje në
veprim → rezultati → CTA**. Kryje është në qendër, jo në fund. Kur mundet, trego ekranin real (shih "Pamja e aplikacionit").

| Dita | Shtylla | Çfarë tregon |
|---|---|---|
| E hënë | Humor "pa Kryje / me Kryje" | Situata e njohur (5 telefonata, "nesër vij", çmimi pas punës) → si e zgjidh një veçori konkrete |
| E martë | Si funksionon në 15 s | Një rrjedhë hap pas hapi: posto kërkesën, merr ofertat, zgjedh, bisedo, vlerëso |
| E mërkurë | Krahaso dhe zgjedh me kokën tënde | Ofertat me çmim dhe afat krah për krah, vlerësimet, punët e kryera, vitet e përvojës, diplomat |
| E enjte | Për mjeshtrit | Kërkesa nga zona dhe zanati yt, njoftimi, "Sot për ty", profili me galeri e diploma, themeluesit falas |
| E premte | Diaspora: rregulloje nga larg | Posto nga Gjermania/Zvicra, oferta, biseda, fotot para/pas, pin-i në hartë, vlerësimi pa ardhur |
| E shtunë | Qetësia dhe siguria | Adresa e saktë vetëm te mjeshtri i zgjedhur, telefoni s'del publik, biseda brenda, blloko/raporto, vlerësimi, mosmarrëveshja |
| E diel | Pyetje me përgjigje nga Kryje | "Sa kushton të ndërrosh bojlerin?" → mos pyet 5 veta, posto dhe krahaso ofertat. Ose anketë: "Cilën punë do postoje sot?" |

### Veçoritë reale (përdor vetëm këto, me këto fjalë)
**Për klientin**
- Posto kërkesë **falas, edhe pa llogari**, në 7 hapa: kategoria, përshkrimi, deri 10 foto, afati (urgjente = nesër,
  ose datë), komuna nga harta, buxheti **opsional** ("Oferta të hapura"), pamja paraprake.
- Kërkesa shkon te **mjeshtrit e asaj kategorie**, ata të komunës tënde të parët (njoftim me email/SMS/push).
- **Oferta me çmim dhe afat përfundimi**. Pronari i krahason: çmimi, afati, vlerësimi ose "Pa vlerësime ende", punët e
  kryera → "Zgjedh këtë mjeshtër". **Ti zgjedh vetë**, askush s'zgjedh për ty.
- **Njoftim në telefon** kur vjen oferta ose mesazh (aplikacioni iOS/Android).
- **Biseda brenda aplikacionit** me mjeshtrin, pa dhënë numrin.
- **"Shëno vendin e saktë në hartë"**: adresa dhe pin-i i dalin **vetëm mjeshtrit që zgjedh ti**. Publiku sheh vetëm komunën.
- Emri yt publikisht del shkurt ("Arben K."), telefoni s'del.
- **Profili i mjeshtrit**: vlerësimet me yje, galeria e punëve, "N vjet përvojë", "Diploma të verifikuara" sipas zanatit
  (vetëm ato që i ka shqyrtuar admini), orari, koha e përgjigjes, verifikimi i email/telefonit.
- **/mjeshtra**: kërko sipas zanatit dhe komunës, filtrat "Punon sot", vlerësimi, "Më të vlerësuarit" Kosovë | Shqipëri.
- "Dërgo një kërkesë" direkt nga profili i një mjeshtri që të pëlqen.
- **Pas punës**: "Mbyll punën" me foto, vlerësimi (një herë, vetëm palët), **fatura PDF** (në web), mosmarrëveshje kur
  diçka shkon keq, raporto dhe **blloko përdoruesin**.
- "Fshij" kërkesën kur s'ka ende ofertë. Hyrje me Google/Apple. Hyrja mbetet e ruajtur.
- **Tutorialet "Bëje vetë"** me butonin "Gjej një profesionist" (mjeshtrit e zanatit në komunën tënde). Një këshillë
  lejohet VETËM si hyrje te kjo: "kjo e bën vetë, kjo jo → posto kërkesë".
**Për mjeshtrin**
- Regjistrohu falas, zgjedh zanatet dhe vitet e përvojës, ngarko diplomat (dalin "të verifikuara" pas shqyrtimit).
- Njoftim për çdo kërkesë të re në zanatin tënd, ata të komunës tënde të parët.
- "Sot për ty", filtrat "Në kategoritë e mia" dhe "Pa oferta ende" = kërkesat ku je i pari.
- Dërgo ofertë me çmim dhe afat. Profil me galeri, vlerësime, orar. Anëtarët themelues: falas përgjithmonë,
  "vendet janë të limituara" (kurrë numri).
**Për diasporën**: gjithçka nga larg: poston, krahason, bisedon, sheh fotot e punës së mbyllur, vlerëson. Pin-i i jep
mjeshtrit vendin e saktë të shtëpisë së prindërve pa telefonata.

### Banka e ideve (merr njërën, mos përsërit brenda 3 javësh, shëno te raporti cilën more)
1. Hë · "5 telefonata, 3 s'përgjigjen, 1 'nesër vij'" vs "1 kërkesë → oferta te telefoni".
2. Hë · "Sa kushton? — Varet…" vs oferta me **çmim dhe afat** para se të fillojë puna.
3. Hë · Babai kërkon numrin e "atij elektricistit" në 20 kontakte → profili me vlerësime dhe biseda brenda.
4. Ma · "Kërkesa në 60 sekonda": foto e rubinetit që pikon → kategoria → afati "urgjente" → publiko. Pa llogari.
5. Ma · Udhëtimi i një pune: kërkesë → 3 oferta → zgjedh → biseda → "Mbyll punën" me foto → vlerësim.
6. Më · Tri oferta për të njëjtin bojler: çmimi, afati, yjet, punët e kryera. "Më e lira s'është gjithmonë zgjedhja."
7. Më · Si ta lexosh një profil: vite përvojë, diploma të verifikuara, galeria, koha e përgjigjes.
8. Enj · "Mjeshtër? Telefoni të njofton kur dikush në komunën tënde kërkon zanatin tënd."
9. Enj · "Pa oferta ende": gjej kërkesat ku je i pari. Galeria e profilit = vitrina jote.
10. Pre · "Ti në Mynih, nëna në Prizren, bojleri u prish": posto, zgjedh, pin-i te shtëpia, fotot kur mbaron.
11. Pre · "Para se të vish për pushime": posto tani punët (lyerja, oborri), gjej shtëpinë gati.
12. Sht · "Adresa jote s'është publike": vetëm mjeshtri që zgjedh ti e sheh. Emri del "Arben K.".
13. Sht · Diçka shkoi keq? Vlerësimi, mosmarrëveshja, raporto, blloko. Fatura PDF për punën.
14. Die · "Ku do të fillonte ti: banjo, kuzhina apo fasada?" + "Posto kërkesën falas dhe krahaso ofertat".
15. Die · Përgjigju një komenti real me ekranin e veçorisë që e zgjidh.

### Pamja e aplikacionit (rekomandohet)
Kur tema është një rrjedhë (Ma, Më, Enj, Sht), trego **ekranin real**: Playwright me pamje telefoni (390x844,
deviceScaleFactor 3) te faqet publike të kryje.com (`/kerkesa/e-re`, `/kerkesa`, `/mjeshtra`, një profil
mjeshtri) dhe vendose në një kornizë telefoni mbi sfondin e markës, me titrën e hapit sipër. Mos trego kurrë të dhëna
personale reale (emra të plotë, telefona, adresa): përdor vetëm faqet publike ose llogaritë demo. Nëse kryje.com s'arrihet,
vizato ekranin si mockup me ngjyrat dhe tekstet e vërteta të aplikacionit. ~~Video AI (Canva) për humorin/diasporën~~ —
E HEQUR nga §A (Anton 17.12): skeçet bëhen karusel me tekst ose me video reale.

Rregullat e vjetra që mbeten: kurrë s'tallet me mjeshtrin, pa politikë, pa fyerje, diaspora kurrë si "qese parash",
shqip i folur dhe i ngrohtë. Skills `kryje-social-strategy`/`kryje-daily-post` me shtyllat e vjetra s'vlejnë për temën.

## 2. ~~Foto AI~~ — E HEQUR nga §A (Anton 17.12). Mos e përdor. Mbetet vetëm si histori.
1. Canva `generate-image`, `aspectRatio: PORTRAIT_9_16`, prompt fotorealist kinematografik që ngjall nostalgji: shtëpi
   shqiptare me gur në fshat, oborr, dritë e ngrohtë në dritare, sobë me dru, oda, duar të vjetra që mbajnë filxhan, valixhe
   te dera; dritë e ngrohtë, **pa tekst, pa logo, pa fytyra të njohura** (njerëz të parë nga pas ose duar janë më mirë).
2. Për rezolucion të plotë: Canva `create-design` me `references: [media_id]`, format "Instagram Story" (ose 9:16), brief
   "vetëm foto në sfond të plotë, pa tekst" → `export-design` PNG → shkarko me `curl` (export-download.canva.com lejohet në
   këtë mjedis) → `foto.png`. 
   **Kur `create-design` kthen `quota_exceeded`** (ndodhi 08.12): `copy-design DAHdINfWe_s` (Story 1080x1920 me një foto) →
   `read-design` me `open_transaction: true` → `edit-design` `keep_open`: fshij elementet e fotos së vjetër (`delete_element`)
   dhe `insert_fill` me `asset_id` = media_id i ri, `top 0, left 0, width 1080, height 1920` → `edit-design` `commit` →
   `export-design` jpg width 1080 → `curl` → `foto.jpg`. Nëse edhe kjo s'ia del, vazhdo pa foto (stili i errët i markës).
3. Kur fotoja është e gjeneruar me AI, në Buffer vendos `isAiGenerated: true` (Instagram dhe TikTok).

## 3. Pamja — §3.1–3.2 (video AI) E HEQURA nga §A (Anton 17.12). Përdor vetëm `render.py` + `music.py` më poshtë.
**Parazgjedhja (Anton, 08.12: "vetëm figurë me tekst, shumica s'e lexojnë → duhet eye catching"): video e vërtetë me lëvizje.**
Canva është Pro që nga 08.12 (rreth 20 përdorime AI në muaj, të përbashkëta me fotot) → **video AI vetëm e hënë, e martë
dhe e premte**; ditët e tjera foto AI + `render.py` (hapi 3). Përdor gjithmonë `engine: h3max` (seedance kërkon miratim të
ri nga Anton-i në çdo bisedë, ndaj s'punon në detyrën automatike).
1. Canva `get-video-production-guide` `production_guide_id: generic`, `engine: h3max` (seedance kërkon plan me pagesë),
   pastaj `create-video` me `offered_engine_options: ["h3max"]`, 9:16, 15 s, 768p, 3–4 shote (hook 0–3 s me veprim që
   kap syrin në sekondën e parë → ngjarja → reagimi), referenca = foto e ditës (`canva_asset` media_id, `presenter`,
   `fictional`), `audio.mode: on-camera` shqip (Anton 08.12: zëri mbetet, por i qartë): ≤ 2 replika ≤ 5 fjalë, shoti
   që flet = medium close-up me gojën të dukshme, `voice_direction` "slow, every syllable articulated, lips exactly in
   sync" + theksi te fjala kyçe me SHKRONJA TË MËDHA (p.sh. "S'KA nevojë"), muzikë e ulët nën zë; replikat edhe si titra;
   pa tekst në kuadër. Nëse kthen `quota_exceeded` (kufiri mujor i AI-së së Canva-s,
   rinisej 1 jan 2027), kalo te hapi 3 dhe thuaja Anton-it në raport.
   Prit 60 s → `get-video-generation-status` → `curl` `download_url` (media.canva.com lejohet) → `ai.mp4`.
2. `python3 <repo>/kit/ai_reel.py spec.json out` — `spec.json`: `video`, `captions` [{t0,t1,text}] (titra për ata pa zë,
   *fjala* = portokalli), `end` {hook, cta, sub}, `end_seconds` 3 → `reel.mp4` (1080x1920, ~18 s) + `cover.png`.
   Kontrollo 5 kuadra me ffmpeg para ngarkimit. `isAiGenerated: true` në IG/TikTok.
3. Vetëm nëse video AI dështon: stili i mëparshëm me foto + tekst (më poshtë).

```bash
pip install -q playwright   # Chromium është te /opt/pw-browsers/chromium
cd /tmp/post && python3 <repo>/kit/render.py spec.json out
```
`spec.json`: `kicker` (p.sh. "PËR TY QË JE LARG"), `hook` (≤ 10 fjalë, *fjala* = portokalli), `cards` (3 karta, ≤ 14 fjalë: kujtim → nevojë → Kryje), `cta`,
`cta_hook`, `photo` (opsionale). Del `out/post.png` (1080x1350), `out/reel.mp4` (1080x1920, ~14 s, pa zë), `out/cover.png`.
Shiko `post.png` dhe një kuadër të reel-it (ffmpeg) para se ta ngarkosh: teksti s'duhet të mbulojë fytyrat dhe duhet të lexohet.
**Anton (09.12):** fotoja s'lëviz më (zoom-i ishte "dizzy"); vetëm teksti ndërrohet me fade 0.6 s dhe qëndron ~0.3 s/fjalë
(min. 4 s) — e bën vetë `render.py`. **Muzikë e lehtë gjithmonë** te reel-i me foto:
```bash
python3 <repo>/kit/music.py <sekondat e reel-it> out/music.wav --seed YYYYMMDD   # --mood nostalgji|ngrohte
ffmpeg -i out/reel.mp4 -i out/music.wav -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart out/reel_audio.mp4
```
Ngarko `reel_audio.mp4` (si `reel.mp4`). Muzika sintetizohet këtu, pa të drejta autori të të tjerëve.

## 4. Ngarkimi (URL e përhershme)
```bash
<repo>/kit/upload.sh media/YYYY/MM/YYYY-MM-DD out/reel.mp4 out/post.png out/cover.png
```
Skripti bën commit + push te dega aktuale dhe pret derisa çdo URL raw të kthejë 200.

## 5. Draftet në Buffer
Kanalet: Facebook Kryje.com `6b1722885ead0a865d4c1968` · Instagram kryjecommercial `6b1722675ead0a865d4c17ad` ·
TikTok kryjepikecom `6b1722f65ead0a865d4c1efd`. Për secilin `create_post` me `schedulingType: automatic`,
`mode: customScheduled`, `saveToDraft: true`, `dueAt` **sot në 19:00** (Anton, 16.12, vetëm ditët e §00) — me offset
nga `get_account` (+01:00 në dimër, +02:00 në verë).
- Instagram: video → `metadata.instagram {type: reel, shouldShareToFeed: true}`, `thumbnailOffset` 500.
- Facebook: `metadata.facebook {type: reel}` me videon (ose `post` me foton).
- TikTok: videoja, `metadata.tiktok {title}`.
- Teksti: TikTok 1–2 rreshta + hashtag-ët; Instagram hook në rreshtin e parë, 2–4 rreshta, CTA, hashtag-ët; Facebook më
  bisedor, me një pyetje në fund dhe lidhjen kryje.com.
Nëse një kanal refuzon videon, provo foton (`post.png`). Nëse prapë jo, vazhdo me të tjerët.

## 5b. Zëri
Buffer s'mund të shtojë muzikë. Në raport sugjero Anton-it një këngë nostalgjike nga biblioteka e TikTok/Instagram për ta
shtuar kur e aprovon (p.sh. një këngë popullore shqiptare me ritëm të ngadaltë).

## 6. Raporti
Shkruaj shkurt, shqip: tema, ora e planifikuar, kanalet ku u krijua drafti (id), lidhjet raw të pamjeve, çfarë dështoi.
Të dielën shto `get_aggregated_post_metrics` për 7 ditët e fundit me një sugjerim për javën tjetër.

- Pa "Tagoje …" në video as në tekst (Anton, 08.12); për komente pyet një pyetje.
- Zëri: **ë-ja në fund të fjalës s'shqiptohet** (Anton 08.12) → te `dialogue` shkruaje si flitet ("nevoj", jo "nevojë"); ë-ja brenda fjalës mbetet ("për", "mjeshtër"). Titrat mbajnë drejtshkrimin.
- **Zëri AI shqip (Anton, 11.12, pas 7 rundesh):** h3max e lexon "q" si "k", "ll" si "l", "nga" krejt gabim, "prej largu" si
  "zhlargu" dhe "Kryje" si "Krije". Te `dialogue` shkruaj "Kryeje" (titra mbetet "Kryje"), shmang q/ll/rr dhe "nga",
  përdor fjalë të Kosovës ("prej Mynihut", "Si e bëre, bir?"), replika 3–5 fjalë. Diaspora: emocion + Kryje e thënë me zë
  (nëna pyet, djali përgjigjet). Puthje vetëm në faqe (AI e afron te goja → më mirë përqafim). Kontrollo që personi hyn,
  jo del (shpina nga kamera kur hyn te porta).

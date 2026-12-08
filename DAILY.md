# Postimi ditor i Kryje — udhëzimi për detyrën e planifikuar

Ky skedar e drejton sesionin e përditshëm në cloud. Lexoje të gjithin para se të fillosh.
Skills `kryje-social-strategy` dhe `kryje-daily-post`, nëse janë të ruajtura, kanë të njëjtat rregulla.

## 0. Rregullat e Anton-it (detyruese)
- **Çdo postim krijohet si DRAFT në Buffer** (`saveToDraft: true`). Anton-i e aprovon vetë. Kurrë publikim direkt.
- Shqip i qartë, i afërt, i ngrohtë, "ti". Audienca 15+ në Kosovë, Shqipëri dhe diaspora (vetëm shqip).
- Gjithmonë "në Kosovë dhe Shqipëri", kurrë vetëm njëra.
- "mjeshtër" edhe në shumës ("5 mjeshtër"), kurrë "mjeshtra". "Zgjedh" (ti zgjedh), jo "zgjidh".
- Pa pretendime pa provë: jo "mijëra përdorues", "qindra kërkesa", "oferta brenda orësh", "mjeshtër të verifikuar"
  për të gjithë, "më i miri". Asnjë numër mjeshtrish ose kërkesash. Asnjë çmim pa e parë te faqja.
- Themeluesit: vetëm "vendet janë të limituara", kurrë numri i vendeve.
- Mesazhet: "Posto kërkesën falas, merr oferta me çmim dhe afat. Ti zgjedh vetë mjeshtrin." · "Mjeshtër? Merr kërkesa nga
  klientët e zonës tënde. Regjistrohu falas: vendet për anëtarët themelues janë të limituara."
- Lidhjet: kryje.com/servicerequest/create · kryje.com/account/register?type=mjeshter · kryje.com/mjeshtra ·
  kryje.com/kerkesa · kryje.com/tutoriale · kryje.com/diaspora · kryje.com/per-mjeshtrit
- Hashtag-ë (3–5): #Kryje #Mjeshter #Kosove #Shqiperi #Elektricist #Hidraulik #Renovim #ShtepiaIme #Diaspora
- Ngjyrat: portokalli #EC6A2C, blu e errët #131C33, blu #2447A8 vetëm për besim, ari #F4B63A vetëm për yje, krem #F8F5EF.

## 1. Tema e ditës — emocion, nostalgji, diaspora (Anton, 08.12)
Anton-i: "kontenti duhet të ketë përmbajtje shqiptare, diçka që emocionohen, u sjell nostalgji, diçka që kanë nevojë —
diçka për diasporën." Pra **jo slide reklamë**: një histori e vogël që prek zemrën, pastaj Kryje si zgjidhje e butë në fund.

Formula: (1) një imazh/kujtim që e njeh çdo shqiptar → (2) dhimbja e vogël e të qenit larg → (3) nevoja konkrete e shtëpisë
→ (4) Kryje: "posto nga larg, mjeshtrit pranë shtëpisë të dërgojnë oferta, ti zgjedh". Toni i ngrohtë, pa patetizëm të tepërt.

| Dita | Shtylla | Shembull hook-u |
|---|---|---|
| E hënë | Shtëpia që të pret | "Shtëpia e prindërve të pret edhe kur je larg." |
| E martë | Prindërit në vendlindje | "Nëna s'të thotë që pikon çatia. Nuk do të të shqetësojë." |
| E mërkurë | Kujtimet e shtëpisë | "Soba me dru, oda, kafja e nënës në mëngjes…" (rinovo pa i humbur kujtimet) |
| E enjte | Për mjeshtrit (vendas) | "Ti je mjeshtri që thërrasin kur s'ka kush tjetër." |
| E premte | Para se të vish | "Kur të vish për festa, ulu me ta. Jo me mjeshtrin." |
| E shtunë | Ëndrra: shtëpia në vendlindje | "Çdo euro e kursyer në mërgim ka një adresë: shtëpia." |
| E diel | Pyetje që prek | "Çfarë të mungon më shumë nga shtëpia? 👇" (oxhaku, oborri, zëri i nënës) |

Simbolet: shtëpia me gur, porta e oborrit, dritarja me dritë, soba me dru, oda, xhezvja e kafes, flija/pita, rrushi në oborr,
qershia, autobusi/aeroporti, valixhet, Merdare/Kapshtica në dhjetor, dasma në gusht, gjyshja në derë. Qytetet e të dy vendeve.
Momentet: dhjetor–janar dhe korrik–gusht (kthimi), 28 Nëntori, 17 Shkurti, Bajramet, Krishtlindjet.
Pa politikë, pa fyerje të askujt, pa e paraqitur diasporën si "qese parash".

## 2. Foto reale
1. Canva `generate-image`, `aspectRatio: PORTRAIT_9_16`, prompt fotorealist kinematografik që ngjall nostalgji: shtëpi
   shqiptare me gur në fshat, oborr, dritë e ngrohtë në dritare, sobë me dru, oda, duar të vjetra që mbajnë filxhan, valixhe
   te dera; dritë e ngrohtë, **pa tekst, pa logo, pa fytyra të njohura** (njerëz të parë nga pas ose duar janë më mirë).
2. Për rezolucion të plotë: Canva `create-design` me `references: [media_id]`, format "Instagram Story" (ose 9:16), brief
   "vetëm foto në sfond të plotë, pa tekst" → `export-design` PNG → shkarko me `curl` (export-download.canva.com lejohet në
   këtë mjedis) → `foto.png`. Nëse nuk ia del, vazhdo pa foto (stili i errët i markës).
3. Kur fotoja është e gjeneruar me AI, në Buffer vendos `isAiGenerated: true` (Instagram dhe TikTok).

## 3. Pamja
```bash
pip install -q playwright   # Chromium është te /opt/pw-browsers/chromium
cd /tmp/post && python3 <repo>/kit/render.py spec.json out
```
`spec.json`: `kicker` (p.sh. "PËR TY QË JE LARG"), `hook` (≤ 10 fjalë, *fjala* = portokalli), `cards` (3 karta, ≤ 14 fjalë: kujtim → nevojë → Kryje), `cta`,
`cta_hook`, `photo` (opsionale). Del `out/post.png` (1080x1350), `out/reel.mp4` (1080x1920, ~14 s, pa zë), `out/cover.png`.
Shiko `post.png` dhe një kuadër të reel-it (ffmpeg) para se ta ngarkosh: teksti s'duhet të mbulojë fytyrat dhe duhet të lexohet.

## 4. Ngarkimi (URL e përhershme)
```bash
<repo>/kit/upload.sh media/YYYY/MM/YYYY-MM-DD out/reel.mp4 out/post.png out/cover.png
```
Skripti bën commit + push te dega aktuale dhe pret derisa çdo URL raw të kthejë 200.

## 5. Draftet në Buffer
Kanalet: Facebook Kryje.com `6b1722885ead0a865d4c1968` · Instagram kryjecommercial `6b1722675ead0a865d4c17ad` ·
TikTok kryjepikecom `6b1722f65ead0a865d4c1efd`. Për secilin `create_post` me `schedulingType: automatic`,
`mode: customScheduled`, `saveToDraft: true`, `dueAt` sot 19:30 (e hënë–e premte) ose 11:00 (e shtunë–e diel), me offset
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

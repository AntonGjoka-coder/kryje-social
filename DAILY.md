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

## 1. Tema e ditës (ora Europe/Belgrade)
| Dita | Shtylla |
|---|---|
| E hënë | Problemi i sezonit + këshillë (dhjetor–shkurt: ngrohja, tubat që ngrijnë, lagështia, oxhaku) |
| E martë | Si funksionon Kryje (posto → oferta → ti zgjedh) |
| E mërkurë | "Bëje vetë": këshillë e shkurtër praktike (lidhje me kryje.com/tutoriale) |
| E enjte | Për mjeshtrit: "Merr kërkesa nga zona jote", themeluesit |
| E premte | Diaspora: "Rregullo shtëpinë në vendlindje pa ardhur" |
| E shtunë | Para/pas ose humor i njohur ("Mjeshtri: vij nesër." — pa fyer mjeshtrit) |
| E diel | Pyetje për komente ("Cila punë në shtëpi ta prish nervin më shumë?") |

Festat e zëvendësojnë shtyllën: 25 dhjetor, 1 janar, 17 shkurt (blu e ar), 14 shkurt, 14 mars, Bajramet, 28 nëntor (kuq e zi).
Diaspora vjen në dhjetor dhe korrik–gusht: "rregulloje para se të vish".
Opsionale: lexo `https://kryje.com/api/servicerequests/latest` ose `https://kryje.com/api/tutorials` për ide reale (pa emra
klientësh, pa numra).

Shmang përsëritjen: `list_posts` (Buffer, org 6b1722016635bc1e2683e7b7, 14 ditët e fundit, edhe draftet). Mos përsërit
temën ose zanatin. Nëse për sot ka tashmë draft ose postim të planifikuar, NDALO.

## 2. Foto reale
1. Canva `generate-image`, `aspectRatio: PORTRAIT_9_16`, prompt fotorealist: skenë shtëpie/pune në Kosovë ose Shqipëri
   (kuzhinë, banjo, ballkon, fasadë, punëtor me rroba pune), dritë natyrale, **pa tekst, pa logo, pa fytyra të njohura**.
2. Për rezolucion të plotë: Canva `create-design` me `references: [media_id]`, format "Instagram Story" (ose 9:16), brief
   "vetëm foto në sfond të plotë, pa tekst" → `export-design` PNG → shkarko me `curl` (export-download.canva.com lejohet në
   këtë mjedis) → `foto.png`. Nëse nuk ia del, vazhdo pa foto (stili i errët i markës).
3. Kur fotoja është e gjeneruar me AI, në Buffer vendos `isAiGenerated: true` (Instagram dhe TikTok).

## 3. Pamja
```bash
pip install -q playwright   # Chromium është te /opt/pw-browsers/chromium
cd /tmp/post && python3 <repo>/kit/render.py spec.json out
```
`spec.json`: `kicker` (etiketa), `hook` (≤ 8 fjalë, *fjala* = portokalli), `cards` (3 karta, ≤ 12 fjalë), `cta`,
`cta_hook`, `photo` (opsionale). Del `out/post.png` (1080x1350), `out/reel.mp4` (1080x1920, ~14 s, pa zë), `out/cover.png`.
Shiko `post.png` dhe një kuadër të reel-it (ffmpeg) para se ta ngarkosh: teksti s'duhet të mbulojë fytyrat dhe duhet të lexohet.

## 4. Ngarkimi (URL e përhershme)
```bash
<repo>/kit/upload.sh out/reel.mp4  media/YYYY/MM/YYYY-MM-DD-reel.mp4
<repo>/kit/upload.sh out/post.png  media/YYYY/MM/YYYY-MM-DD-post.png
<repo>/kit/upload.sh out/cover.png media/YYYY/MM/YYYY-MM-DD-cover.png
```
Kontrollo që URL-ja raw kthen 200 (`curl -sI`), përndryshe prit 30 s dhe provo përsëri.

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

## 6. Raporti
Shkruaj shkurt, shqip: tema, ora e planifikuar, kanalet ku u krijua drafti (id), lidhjet raw të pamjeve, çfarë dështoi.
Të dielën shto `get_aggregated_post_metrics` për 7 ditët e fundit me një sugjerim për javën tjetër.

# Optimizare media și verificarea metadatelor

Pachetul media local a scăzut de la **313,848,279 la 57,398,635 bytes** (81.7% reducere). Comparația include fotografiile, SVG, MP4, documentele și arhiva care existau inițial în `assets`. Resursele furnizorilor găzduite acum în `assets/vendor` au o proveniență și un inventar separat.

## Imagini responsive

Pentru 92 imagini, variantele maxime însumează 31,282,526 bytes, față de 163,288,953 bytes înainte (80.8% reducere). Toate cele 212 variante ocupă 44,132,294 bytes în pachet. Browserul poate alege o singură variantă pentru fiecare afișare.

Dimensionarea pornește de la 876 măsurători ale dreptunghiurilor efective în Chromium, la 375, 768, 1440 și 1920 px, pentru 16 fișiere HTML. Au fost incluse imagini, video și dreptunghiurile sliderelor. La `object-fit: cover` contează ambele laturi. Broșura permite mărirea, iar fotografiile eroilor se întind pe ecran. Seturile au până la trei lățimi, fără mărirea peste dimensiunea sursei. `docs/media-manifest.json` consemnează și lățimile efective pe pagină și viewport.

Conversia aplică orientarea EXIF, reține profilul ICC și verifică egalitatea canalului alpha redimensionat. Pentru WebP deja eficient la aceeași rezoluție se păstrează bitstream-ul original când ocupă mai puțin spațiu. Niciun fallback maxim nu depășește numărul de bytes al sursei.

SSIM în luminanță pentru 212 variante, calculat pe ferestre 8×8 între referința redimensionată Lanczos și decodarea rezultatului, după scalarea la cel mult 720 px: minim **0.97510**, mediană **0.99207**. Acest indicator verifică pierderea de compresie la aceeași geometrie. Comparația vizuală efectivă a paginii apare în raportul QA.

| Fișier original | Rezoluție originală | Lățimi WebP | Bytes înainte | Bytes fallback | Reducere |
| --- | ---: | --- | ---: | ---: | ---: |
| Wienerberger 20 years (624).JPG | 6720×4480 | 640, 1280 | 12,677,227 | 110,154 | 99.1% |
| vladilas-2024-09-25-global-growth-delta-print-0100.jpg | 5272×3948 | 640, 1216 | 10,893,202 | 315,674 | 97.1% |
| AB0A9352.jpg | 4200×2800 | 640, 1280, 2560 | 10,493,876 | 1,179,516 | 88.8% |
| w Events - Marketing.jpg | 5472×3648 | 640, 1408 | 9,784,891 | 92,154 | 99.1% |
| Incentives-Slider1.webp | 6016×4016 | 640, 1280, 2560 | 9,184,816 | 1,530,582 | 83.3% |
| DSC_1707.jpg | 4500×3004 | 640, 1280 | 8,546,549 | 236,086 | 97.2% |
| DSC01636.JPG | 3835×2557 | 640, 1280 | 8,213,846 | 396,170 | 95.2% |
| BusinessTravelManagement-Slider1.webp | 7360×4912 | 640, 1280, 2560 | 4,231,172 | 500,664 | 88.2% |
| transport-feroviar.webp | 8256×5504 | 640, 960 | 3,936,496 | 140,484 | 96.4% |
| aLeisure Experiente1.webp | 6048×4024 | 640, 1280, 1600 | 3,915,826 | 516,542 | 86.8% |
| Marketing&PR-Slider1.jpg | 6720×3068 | 640, 1280, 2560 | 3,349,729 | 401,494 | 88.0% |
| TeamBuilding-Slider3.webp | 4032×3024 | 640, 1280, 2560 | 3,110,090 | 1,824,014 | 41.4% |
| aLeisure Slider 2.webp | 3024×3780 | 640, 1280, 2560 | 3,072,900 | 2,762,768 | 10.1% |
| asigurari-calatorie.webp | 6720×4480 | 640, 960 | 2,948,334 | 73,266 | 97.5% |
| BusinessEvents4.webp | 6720×4480 | 640, 1280 | 2,901,014 | 161,966 | 94.4% |
| transferuri-private.webp | 8192×5464 | 640, 960 | 2,746,428 | 85,132 | 96.9% |
| 1. Mirela Hostina - General manager.jpg | 4376×5087 | 640, 1280, 2048 | 2,684,347 | 496,692 | 81.5% |
| aLeisure slider 1.webp | 4160×5383 | 640, 1280, 2560 | 2,669,380 | 1,575,178 | 41.0% |
| networking-gastronomie.webp | 5600×3733 | 640, 960 | 2,441,594 | 59,932 | 97.5% |
| 1. Oana Varvaroi-Pintilie - Key Account Manager.jpg | 3645×4395 | 640, 1280, 2048 | 2,440,242 | 791,168 | 67.6% |
| BusinessTravelManagement-Slider2.webp | 8368×5584 | 640, 1280, 2560 | 2,319,248 | 500,648 | 78.4% |
| ABExperience-Slider2.webp | 5240×2944 | 640, 1280, 2560 | 2,312,008 | 997,130 | 56.9% |
| 1. Liliana Tone - Senior Business Travel Consultant.jpg | 4437×4922 | 640, 1280, 2048 | 2,288,507 | 437,464 | 80.9% |
| IMG2764.jpg | 2250×3000 | 640, 1280 | 2,212,986 | 513,636 | 76.8% |
| 1. Camelia Kostov - Business Events Coordinator2.jpg | 4303×4919 | 640, 1280, 2048 | 2,148,398 | 440,346 | 79.5% |
| CorporateEvents-Slider1.webp | 4895×3268 | 640, 1280, 2560 | 2,080,652 | 753,698 | 63.8% |
| Teambuilding3.webp | 4256×2832 | 640, 1280 | 1,979,752 | 317,394 | 84.0% |
| Total & Napoca Rally Academy-0006.jpg | 4096×2731 | 640, 1280, 2560 | 1,943,336 | 239,968 | 87.7% |
| intalniri-afaceri.webp | 4918×3305 | 640, 960 | 1,903,426 | 110,976 | 94.2% |
| bleisure.webp | 4372×2910 | 640, 960 | 1,829,072 | 208,532 | 88.6% |
| evenimente-speciale.webp | 6720×4480 | 640, 960 | 1,762,560 | 77,552 | 95.6% |
| TeamBuilding-Slider2.webp | 4256×2832 | 640, 1280, 2560 | 1,739,648 | 868,398 | 50.1% |
| cazare-logistica.webp | 8256×5504 | 640, 960 | 1,728,682 | 56,004 | 96.8% |
| OGN_4217.JPG | 1600×1065 | 640, 1344 | 1,342,974 | 199,722 | 85.1% |
| marketing-and-pr3.webp | 4000×2604 | 640, 1280 | 1,342,190 | 251,132 | 81.3% |
| delegatii-speciale.webp | 6720×4480 | 640, 960 | 1,142,084 | 64,734 | 94.3% |
| localizare.webp | 6000×4000 | 640, 960 | 1,128,300 | 97,586 | 91.4% |
| ABExperience-Slider3.webp | 3000×2000 | 640, 1280, 2560 | 1,108,258 | 959,668 | 13.4% |
| Incentive3.webp | 4608×3072 | 640, 1280 | 995,274 | 244,896 | 75.4% |
| BusinessTravelManagement-Slider3.webp | 5359×3573 | 640, 1280, 2560 | 971,746 | 372,120 | 61.7% |
| Teambuilding1.webp | 4256×2832 | 640, 1280 | 971,266 | 155,172 | 84.0% |
| aLeisure resorts.webp | 3000×2173 | 640, 1280 | 885,092 | 394,878 | 55.4% |
| TeamBuilding-Slider1.webp | 4256×2832 | 640, 1280, 2560 | 881,680 | 488,386 | 44.6% |
| Marketing&PR-Hero.jpg | 3213×2832 | 640, 1280 | 871,896 | 119,458 | 86.3% |
| IMG_4186.jpeg | 2519×2142 | 640, 1280 | 838,403 | 154,118 | 81.6% |
| Incentive1.webp | 4608×3456 | 640, 1280 | 832,124 | 200,128 | 75.9% |
| Explore Transilvania Hunedoara.webp | 3861×2071 | 640, 1024 | 801,532 | 178,138 | 77.8% |
| IMG_4434.jpeg | 2016×1512 | 640, 1280 | 797,771 | 223,750 | 72.0% |
| rent-a-car.webp | 5356×3571 | 640, 960 | 690,974 | 75,262 | 89.1% |
| Marketing&PR-Slider3.webp | 4000×2667 | 640, 1280, 2560 | 667,718 | 592,206 | 11.3% |
| IMG_0210.jpeg | 1512×2016 | 640, 1280 | 631,237 | 297,584 | 52.9% |
| aLeisure Slider 3.webp | 2481×1653 | 640, 1280, 2481 | 602,788 | 602,788 | 0.0% |
| bun (4)-min.webp | 2880×1620 | 640, 1280, 2560 | 537,532 | 486,046 | 9.6% |
| ABExperience-Slider1.webp | 5000×3337 | 640, 1280, 2560 | 524,898 | 266,242 | 49.3% |
| bun (3)-min.webp | 2880×1620 | 640, 1280, 2560 | 452,730 | 346,914 | 23.4% |
| WhatsApp Image 2026-11-19 at 13.34.31.jpeg | 1536×1024 | 640, 1280 | 430,979 | 219,504 | 49.1% |
| Explore Banat Crisana 1.webp | 2000×1124 | 640, 1024 | 394,642 | 201,418 | 49.0% |
| IMG_3212.jpeg | 1512×2016 | 640, 1152 | 389,868 | 136,782 | 64.9% |
| transport-aerian.webp | 4239×2830 | 640, 960 | 351,408 | 56,956 | 83.8% |
| BusinessEvents2.webp | 2464×1632 | 640, 1280 | 346,420 | 179,840 | 48.1% |
| Explore Dobrogea Delta 4.webp | 5760×3840 | 640, 832 | 338,760 | 50,684 | 85.0% |
| bun-min.webp | 2880×1620 | 640, 1280, 2560 | 306,134 | 256,748 | 16.1% |
| banner home-43.jpg | 798×438 | 640, 798 | 293,491 | 78,164 | 73.4% |
| Marketing&PR-Slider2.webp | 2048×1367 | 640, 1280, 2048 | 264,608 | 264,608 | 0.0% |
| Brosura6.webp | 1448×1086 | 640, 1448 | 263,586 | 263,586 | 0.0% |
| Explore Connect Moments picnic la birou.webp | 800×1199 | 640 | 260,602 | 245,560 | 5.8% |
| Brosura8.webp | 1448×1086 | 640, 1448 | 254,250 | 254,250 | 0.0% |
| CorporateEvents-Slider2.webp | 3968×2645 | 640, 1280, 2560 | 245,132 | 111,386 | 54.6% |
| Brosura7.webp | 1448×1086 | 640, 1448 | 238,136 | 238,136 | 0.0% |
| Brosura9.webp | 1448×1086 | 640, 1448 | 236,970 | 236,970 | 0.0% |
| Brosura1.webp | 1448×1086 | 640, 1448 | 233,800 | 233,800 | 0.0% |
| Brosura2.webp | 1448×1086 | 640, 1448 | 233,028 | 233,028 | 0.0% |
| Brosura3.webp | 1448×1086 | 640, 1448 | 229,070 | 229,070 | 0.0% |
| Brosura5.webp | 1448×1086 | 640, 1448 | 220,202 | 220,202 | 0.0% |
| Brosura4.webp | 1448×1086 | 640, 1448 | 216,310 | 216,310 | 0.0% |
| CorporateEvents-Slider3.webp | 2077×905 | 640, 1280, 2077 | 210,920 | 210,920 | 0.0% |
| marketing-and-pr2.webp | 1200×1600 | 640, 1200 | 179,892 | 179,892 | 0.0% |
| Teambuilding2.webp | 960×763 | 640, 960 | 173,568 | 173,568 | 0.0% |
| Explore leader.webp | 2500×1667 | 640, 1280, 2048 | 159,552 | 128,412 | 19.5% |
| peakpx.webp | 1280×860 | 640, 832 | 155,426 | 114,878 | 26.1% |
| aLeisure private escapes.webp | 800×1067 | 640 | 142,690 | 114,780 | 19.6% |
| 1. Raluca Stefania Vilcu - Senior Business Travel Consultant.jpg | 853×1012 | 640, 853 | 119,967 | 85,244 | 28.9% |
| Explore Nature vitality hiking.webp | 800×533 | 640, 800 | 110,646 | 110,646 | 0.0% |
| 1. Sabina Nuta - Marketing and Sales Assistant.jpg | 853×1000 | 640, 853 | 105,895 | 66,876 | 36.8% |
| Explore Soul Retreats glamping 2.webp | 800×544 | 640, 800 | 96,204 | 96,204 | 0.0% |
| Explore Muntenia Bucuresti 2.webp | 1000×750 | 640, 768 | 95,032 | 75,086 | 21.0% |
| Explore traditii.webp | 800×533 | 640, 800 | 89,314 | 89,314 | 0.0% |
| Explore Balance Focus Yoga.webp | 800×533 | 640, 800 | 83,872 | 83,872 | 0.0% |
| aLeisure Aventura.webp | 800×1064 | 640, 800 | 82,452 | 82,452 | 0.0% |
| aLeisure Concept Experienta.webp | 800×1035 | 640, 800 | 82,292 | 82,292 | 0.0% |
| about-us-poster.jpg | 1920×818 | 640, 1280, 1920 | 73,784 | 61,826 | 16.2% |
| horizontal-shot-of-a-multi-generational-family-jum-2026-01-11-08-44-36-utc.webp | 800×533 | 640 | 71,350 | 56,952 | 20.2% |

## Video

`assets/about-us-web.mp4`: 11,516,066 → 10,217,838 bytes (11.3% reducere). Flux H.264, pixeli yuv420p BT.709, 1920×818, 30 fps, 35,50 s, fără pistă audio în ambele variante pentru web. Conversia din masterul HEVC a folosit FFmpeg/libx264, CRF 24, scalare Lanczos, `faststart`. SSIM FFmpeg pe toate cadrele față de MP4 anterior este **0,990535**. Posterul, autoplay, loop, muted, playsinline și fallbackul controls sunt administrate de aceleași elemente și cod al paginii.

## Metadate sensibile

ExifTool 13.36 a detectat localizare în fotografia `vladilas-2024-09-25-global-growth-delta-print-0100.jpg` și în `IMG_8846.JPG`, care era de fapt un container QuickTime fără referințe. Coordonatele nu au fost consemnate. Fotografia a fost mai întâi curățată fără recomprimare și comparată prin hash al pixelilor decodați, profil ICC și orientare. Varianta publicată este WebP. După conversie și arhivare, verificarea a analizat 322 de fișiere raster și video, inclusiv fișierele din `assets/vendor`: zero câmpuri EXIF, GPS, XMP, IPTC sau QuickTime GPS. [Inventarul de nume de câmpuri, fără valori](../.audit/performance/published-sensitiveGroups.json).

## Scoaterea surselor din pachetul public

47 de fișiere fără referințe (135.817.454 bytes) au fost scoase din pachet după verificarea numelor din HTML, CSS și JavaScript, inclusiv comentarii și resurse Webflow localizate. Prima analiză a omis 14 imagini folosite prin spații escapate în CSS. Testele QA au identificat răspunsurile 404, iar sursele au fost restaurate din snapshot. Verificarea finală decodează URL-uri, entități HTML și escape-uri CSS. Nouă dintre cele 14 fotografii au primit variante optimizate. Celelalte cinci au rămas la căile originale. Sliderele și broșura folosesc liste explicite de fișiere, verificate separat. Originalele celor 92 de seturi au fost scoase după integrare și verificarea absenței adreselor anterioare în codul activ. Snapshotul privat `.audit/baseline` păstrează sursele inițiale pentru reproducere. Nu încărca `.audit` în document root.

| Resursă fără referințe | Bytes scoși | Bytes publici rămași |
| --- | ---: | ---: |
| 01- about us.mp4 | 44,638,521 | 0 |
| TON_2379.jpg | 15,191,609 | 0 |
| DSC02722.JPG | 11,010,048 | 0 |
| ABE05489.JPG | 5,570,560 | 0 |
| A Z U R-162.jpg | 4,253,398 | 0 |
| IMG_8846.JPG | 3,698,377 | 0 |
| Teambuilding4.webp | 3,244,644 | 0 |
| Marketing&PR-Slider1.webp | 3,053,004 | 0 |
| Incentive2.webp | 2,616,952 | 0 |
| 1. Raluca Stefania Vilcu - Senior Business Travel Consultant.webp | 2,362,166 | 0 |
| Incentives-Slider2.webp | 2,347,728 | 0 |
| 1. Mirela Hostina - General manager.webp | 1,888,800 | 0 |
| 1. Sabina Nuta - Marketing and Sales Assistant.webp | 1,846,348 | 0 |
| 1. Camelia Kostov - Business Events Coordinator2.webp | 1,839,112 | 0 |
| prysmian_roadshow_42.jpg | 1,761,777 | 0 |
| BusinessEvents1.webp | 1,757,962 | 0 |
| prysmian roadshow 4.HEIC | 1,715,645 | 0 |
| 1. Oana Varvaroi-Pintilie - Key Account Manager.webp | 1,685,408 | 0 |
| Incentives-Slider3.webp | 1,676,590 | 0 |
| IMG_1003.jpeg | 1,670,294 | 0 |
| accomplishment-agreement-business-1249158.jpg | 1,636,613 | 0 |
| ABE054892.JPG | 1,582,232 | 0 |
| Prysmian_-roadshow_1.jpg | 1,549,055 | 0 |
| prysmian_roadshow_4.jpg | 1,548,895 | 0 |
| jpegmini_optimized.zip | 1,548,084 | 0 |
| 1. Liliana Tone - Senior Business Travel Consultant.webp | 1,462,500 | 0 |
| TeamBuilding5.webp | 1,300,970 | 0 |
| ser_-_sibiu.jpg | 1,243,727 | 0 |
| IMG_0916.jpeg | 1,101,387 | 0 |
| CorporateEvents-Hero.webp | 1,082,024 | 0 |
| IMG_1008.jpeg | 1,048,091 | 0 |
| TOTAL-334.jpg | 1,010,936 | 0 |
| Evenimente Online.webp | 714,160 | 0 |
| IMG_1004.jpeg | 674,687 | 0 |
| Roadshow.webp | 605,856 | 0 |
| BusinessEvents3.webp | 581,934 | 0 |
| IMG_1007.jpeg | 577,307 | 0 |
| 2K4A2792.webp | 526,342 | 0 |
| Incentives-Hero.webp | 518,694 | 0 |
| Marketing&PR-Hero.webp | 454,770 | 0 |
| TeamBuilding-Hero.webp | 286,746 | 0 |
| marketing-and-pr1.webp | 267,544 | 0 |
| w Events - business meeting pauza.webp | 242,744 | 0 |
| w Events - marketing 2.webp | 160,644 | 0 |
| marketing-and-pr-4.webp | 149,058 | 0 |
| conferinta sibiu ser.jpg | 88,436 | 0 |
| icon-new2.png | 25,075 | 0 |

## Reproducere

`scripts/optimize-media.py` citește snapshotul și măsurătorile din `.audit/performance/display.json`. Folosește Pillow pentru encodare și NumPy pentru SSIM. `scripts/apply-media.py` aplică mapările în site. Manifestul JSON păstrează bytes, rezoluții și SSIM pentru fiecare variantă. Materialele de audit păstrează scripturile de colectare, scorul SSIM video, inventarul metadatelor și rapoartele Lighthouse originale.

## Lighthouse înainte și după

Pagina principală a fost măsurată în 12 navigări separate cu profil nou de Chromium. Tabelul prezintă mediana a trei rulări pentru fiecare combinație de versiune și profil. Profilul mobil simulează 412×823 px, DPR 1,75, 150 ms RTT, 1.638,4 kbps și CPU încetinit de 4 ori. Profilul desktop simulează 1350×940 px, DPR 1, 40 ms RTT, 10.240 kbps și CPU 1×. Lighthouse 12.8.2, același Chromium local și același executabil Apache pentru ambele versiuni. Versiunea inițială a încărcat dependențele externe și și-a aplicat politica CSP originală. Versiunea finală a aplicat CSP-ul nou și compresia gzip în Apache. Reflectă configurația de lansare testată local. Testele au rulat în serie în varianta de document root corespunzătoare, fără cache între navigări. Variația este mai pronunțată pentru pagina cu slide-uri temporizate.

| Profil | Stare | Performance | Accessibility | Best Practices | SEO | FCP (s) | LCP (s) | Speed Index (s) | TBT (ms) | CLS | Transfer (bytes) | Cereri externe |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| mobile | Înainte | 41 | 87 | 96 | 100 | 2.74 | 131.17 | 10.37 | 855 | 0.000 | 25,118,585 | 40 |
| mobile | După | 51 | 96 | 96 | 100 | 1.89 | 11.78 | 4.01 | 944 | 0.000 | 2,017,479 | 0 |
| desktop | Înainte | 68 | 87 | 96 | 100 | 0.79 | 21.21 | 2.85 | 56 | 0.018 | 25,219,285 | 42 |
| desktop | După | 84 | 92 | 96 | 100 | 0.63 | 2.38 | 1.55 | 113 | 0.019 | 2,115,114 | 0 |

Scorurile din tabel sunt măsurate automat. Elementul LCP al paginii principale este stratul cu fotografia sliderului. Primul cadru este preîncărcat și sincronizat cu varianta selectată de slider. Secvențele și intervalele animației sunt păstrate. LCP-ul mobil de laborator rămâne ridicat. Nu sunt disponibile date Core Web Vitals din trafic real sau măsurători INP. TBT reprezintă un indicator de laborator pentru disponibilitatea firului principal.

Rapoartele JSON integrale se află în `.audit/performance/lighthouse/`. [Rezultate pe fiecare rulare și parametri](../.audit/performance/lighthouse/summary.json).

**Evaluarea tehnică a performanței: 68/100, risc rezidual mediu.** Transferul median al paginii principale a scăzut cu aproximativ 92% pe ambele profiluri. Desktopul a ajuns la un LCP de 2,38 s. Pe mobil, LCP de 11,78 s și TBT de 944 ms rămân costuri importante. TBT median a crescut de la 855 la 944 ms pe mobil și de la 56 la 113 ms pe desktop. Intervalele mobile se suprapun între rulări (358–858 și 648–1215 ms). Pe desktop, toate cele trei rulări finale au avut TBT mai mare decât cele inițiale. Evaluarea tehnică include aceste limite și se referă la site-ul testat local.

În diagnosticul firului principal, timpul median pentru stiluri și layout a crescut de la 328 la 484 ms pe desktop și de la 1.160 la 1.547 ms pe mobil. Evaluarea scripturilor a crescut de la 237 la 346 ms pe desktop și de la 1.346 la 1.772 ms pe mobil. În rapoartele mobile, sarcinile lungi sunt atribuite în principal documentului HTML, chunkurilor Webflow și `mishuscript.js`. FontLoader este asociat cu circa 11 ms mediani peste pragul de 50 ms al sarcinilor lungi mobile. Fiecare rulare mobilă a solicitat 21 de fișiere font distincte, iar fiecare rulare desktop a solicitat 22. În captura finală, foaia locală de fonturi apare de două ori, cu și fără parametrul generat de FontLoader (circa 2,7 kB fiecare).

Lighthouse a înregistrat și o scădere a indicelui de viteză al CPU-ului de laborator: mediană 888,5 → 533,5 pe mobil și 688,5 → 503,5 pe desktop. Această variație limitează atribuirea diferenței de TBT unei modificări de cod. Obiectivul de absență a oricărei regresii de performanță rămâne neconfirmat.

## Comparația intercalată după deduplicarea foii de fonturi

După seria de mai sus, adresa CSS statică a fonturilor a fost aliniată cu adresa solicitată de FontLoader. În toate cele patru navigări ale candidatului există un singur transfer de bytes pentru această foaie. Testele Playwright și encodările media au fost oprite pe durata acestei serii. Cele două variante au fost alternate, cu ordinea inversată la a doua pereche a aceluiași profil. Au fost folosite același Chromium, aceeași versiune Lighthouse și aceleași setări de emulare ca în seria inițială. Indicele CPU este cel raportat de Lighthouse la fiecare navigare.

| Ordine | Profil | Pereche | Versiune | Indice CPU | Performance | TBT (ms) | LCP (s) | Transfer (bytes) |
| ---: | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | mobile | 1 | Inițială | 1225.5 | 54 | 317 | 129.14 | 25,118,618 |
| 2 | mobile | 1 | Finală | 1404 | 63 | 383 | 11.70 | 2,014,780 |
| 3 | desktop | 1 | Finală | 1247.5 | 87 | 27 | 2.38 | 2,112,415 |
| 4 | desktop | 1 | Inițială | 698 | 69 | 45 | 21.21 | 25,219,286 |
| 5 | mobile | 2 | Finală | 867.5 | 57 | 520 | 9.59 | 2,014,780 |
| 6 | mobile | 2 | Inițială | 1244 | 50 | 465 | 130.27 | 25,118,416 |
| 7 | desktop | 2 | Inițială | 1181 | 68 | 52 | 21.49 | 25,219,203 |
| 8 | desktop | 2 | Finală | 1153 | 85 | 11 | 2.39 | 2,112,415 |

[Rezultatele celor opt rulări și medianele pe profil](../.audit/performance/lighthouse/interleaved/summary.json).

Pe mobil, medianele intercalate sunt **52 → 60 Performance**, **129,70 → 10,64 s LCP**, **25,12 → 2,01 MB** transfer și **391 → 451,75 ms TBT**. Candidatul a avut cu 66 ms, apoi cu 55,5 ms mai mult TBT în cele două comparații. Indicele CPU median a fost 1.234,75 înainte și 1.135,75 după, cu o diferență de aproximativ 8%.

Pe desktop, medianele sunt **68,5 → 86 Performance**, **21,35 → 2,38 s LCP**, **25,22 → 2,11 MB** și **48,5 → 19 ms TBT**. În perechea cea mai apropiată ca indice CPU (1.181 înainte și 1.153 după), TBT a scăzut de la 52 la 11 ms. FCP desktop a variat de la 0,77 la 0,84 s. Toate cele patru navigări ale candidatului au înregistrat zero cereri externe.

Creșterea TBT desktop din seria anterioară nu s-a reprodus după alternarea versiunilor. Ambele comparații mobile arată o creștere mică a TBT, iar LCP mobil de laborator depășește în continuare 10 secunde. Aceste limite rămân deschise în evaluarea tehnică.

# Raport final de remediere — 16 decembrie 2026

## Concluzie și domeniul verificat

Cele șase teme au fost tratate cu Frontend Engineer, Backend Engineer, UI/UX Designer, Security Engineer, QA Engineer și Performance Engineer, cu responsabilități separate și integrare revizuită de coordonator. Testele au folosit copia nemodificată din `.audit/baseline`, browser real și Apache local real. Nu s-a publicat site-ul și nu s-au trimis e-mailuri reale.

Designul, layout-ul, culorile și tipografia au fost păstrate. Comparația sursei confirmă textul vizibil și structura elementelor identice pentru toate cele 14 pagini nejuridice, inclusiv fișierele vechi păstrate pentru referință. Textele celor două documente juridice au fost actualizate intenționat, fără schimbarea structurii lor vizuale. Media a fost re-encodată; nu este declarată identitate pixel cu pixel pentru fotografiile comprimate.

**Lansarea rămâne condiționată de confirmările juridice, drepturile de publicare și activarea/verificarea Resend și cPanel.** Nu este declarată conformitatea GDPR garantată sau trecerea Core Web Vitals pentru traficul real.

## Statusul celor șase probleme

| Problemă | Status verificat | Dovezi | Severitate reziduală |
|---|---|---|---|
| Media supradimensionată | Optimizarea implementată; obiectivul strict „zero regresii de performanță” nu este demonstrat | 92 imagini / 212 variante responsive, video optimizat; TBT mobil crește modest în comparația finală, deși transferul, FCP, LCP și scorul Performance se îmbunătățesc | Medie pentru LCP/TBT mobil; scăzută pentru dimensiunile resurselor |
| Trei pagini vechi | Rezolvat tehnic | 301 într-un singur pas, destinații 200, canonical/linkuri actualizate, sitemap cu 13 pagini active; 27 verificări Apache | Scăzută; trebuie confirmată aplicarea regulilor în contul cPanel |
| Dependențe Webflow externe | Rezolvat pentru experiența publică verificată | 120 resurse localizate și inventariate; zero cereri externe în testele cu domeniile Webflow blocate; configurația IX2 neschimbată | Scăzută tehnic; drepturile de export/șablon/media necesită confirmarea proprietarului |
| Documente juridice | Actualizate tehnic; confirmări materiale rămase | Politica de confidențialitate include cookie-urile și fluxurile reale; termenii nu mai prezintă identificatori nesiguri drept fapte confirmate | Medie până la confirmarea operatorului, temeiurilor, retenției, furnizorilor și newsletterului |
| CSP strictă | Rezolvat în configurația testată | Report-Only urmat de blocare; hash-uri pentru cod inline și regula CSS introdusă de runtime, fără origini externe | Scăzută; `style-src-attr 'unsafe-inline'` rămâne necesară pentru layout și IX2 |
| GPS și metadate sensibile | Rezolvat pentru setul publicabil verificat | ExifTool 13.36: 322 fișiere, zero grupuri EXIF/GPS/IPTC/XMP sau GPS QuickTime | Scăzută; repetarea verificării este necesară pentru imagini noi |

## Media: rezultate și fidelitate

| Set | Înainte | După | Reducere |
|---|---:|---:|---:|
| Media locală, fără directorul vendor adăugat | 313.848.279 B | 57.398.635 B | 81,71% |
| Cele 92 surse comparate cu variantele lor maxime | 163.288.953 B | 31.282.526 B | 80,84% |
| Toate variantele responsive publicate | — | 44.132.294 B / 212 fișiere | Browserul selectează varianta potrivită |

Rezoluțiile pornesc de la 876 de măsurători ale afișării. Orientarea și profilurile ICC au fost păstrate, iar transparența verificată. SSIM pentru variantele de imagine, comparate cu referințe redimensionate, este minimum 0,97510 și mediană 0,99207. Videoclipul activ păstrează 1920×818, 30 fps și durata de aproximativ 35,5 secunde; reducerea este 11,3%, cu SSIM 0,990535. Muted, loop, playsinline și comportamentul de fundal rămân intacte.

Selecția rezoluției fundalurilor ține cont de dimensiunea elementului, decuparea `cover` și DPR; timpii, straturile și tranzițiile sliderului sunt păstrate. Broșura își actualizează `srcset` la schimbarea paginii și la extindere. Cele nouă pagini sunt preîncărcate când utilizatorul se apropie de broșură, păstrând navigarea și zoom-ul.

Au fost retrase 47 de fișiere confirmate ca nereferențiate, după căutări în HTML/CSS/JS, runtime și listele dinamice explicite. Verificarea finală include URL-uri codificate și spații escapate CSS. O omisiune intermediară de 14 URL-uri CSS a fost detectată de QA și remediată: toate au fost restaurate, nouă optimizate și cinci mici păstrate la adresa inițială. Originalele sunt conservate în copia privată `.audit/baseline`, care nu trebuie publicată.

[Tabelul fiecărei imagini, video și surse retrase](media-optimization.md) · [Manifest cu variante, bytes și SSIM](media-manifest.json).

## Pagini vechi și SEO

| URL vechi | Destinație permanentă |
|---|---|
| `/service.html` | `/businessevents.html` |
| `/businesstravelmanagement2.html` | `/businesstravelmanagement.html` |
| `/leisuretravel.html` | `/leisure.html` |

Regulile Apache rezolvă direct schema, domeniul și pagina, păstrând query string-ul. Testele HTTP/HTTPS, cu și fără www, nu au identificat lanțuri sau bucle. Linkul activ către Leisure vechi a fost actualizat, iar cele trei canonical-uri de referință indică destinațiile. Fișierele istorice rămân disponibile în repository; Apache nu le servește drept pagini active. Un URL inexistent produce un 404 real. `scripts/verify_site.py` verifică paginile, ancorele, resursele CSS, formularele și sitemap-ul.

## Resurse și animații Webflow

Localizarea include CSS-ul DevFlow, segmentele și intrările JavaScript Webflow, jQuery, Web Font Loader, fonturi Google/Material Icons, imagini și pictograme CDN. Kitul Adobe definea numai Fraunces Variable, fără consumatori în CSS sau fonturi calculate; a fost eliminat după verificare, fără substituirea fonturilor vizibile. SRI și hash-urile fișierelor localizate sunt verificate.

Configurația IX2 conține **182 de evenimente și 90 de liste de acțiuni**. Porțiunea de inițializare până la finalul fișierului păstrează SHA-256:

`ea3ba049d8e2f6e7cd38a034f4ddb89e698c012401c40c15e5546cb5ae496402`

Nu s-au schimbat easing-ul, delay-urile, duratele sau ordinea acțiunilor. Au fost verificate efecte de apariție și derulare, cursor, hover, navbar desktop/mobil, FAQ, slider hero, carduri și broșură, plus video. Cele 14 tipuri IX2 rămân în configurație; unele provin din șablon și nu au ținte active în site. Testimonialele și taburile de contact erau comentate, iar lightbox/Lottie active nu au fost identificate. Dropdown-ul demonstrativ aparținea paginii vechi redirecționate, nu unui serviciu activ eliminat.

Editorul de administrare găzduit de Webflow nu este o funcție a site-ului public exportat: inițializarea sa externă este dezactivată inclusiv pentru `?edit`. Runtime-ul public și inițializările animațiilor au fost păstrate. Formularele folosesc exclusiv endpointul propriu, nu Webflow Forms.

[Inventar și licențe](webflow-migration.md) · [Manifestul celor 120 de resurse](webflow-localization-manifest.json).

## CSP, server și verificări de securitate

Politica HTTP definește `default-src`, `script-src`, `style-src`, `style-src-elem`, `style-src-attr`, `img-src`, `font-src`, `connect-src`, `media-src`, `frame-src`, `worker-src`, `object-src`, `base-uri`, `form-action` și `frame-ancestors`. Nu permite wildcard-uri, gazde externe, `unsafe-eval` sau scripturi `unsafe-inline`. Stilurile din atribute rămân singura excepție inline generală, necesară designului și transformărilor IX2. Blocurile statice și regula de focus injectată de runtime au hash-uri exacte.

Au trecut 26 de vizite în Report-Only și 26 după activarea politicii restrictive, pe toate cele 13 pagini active la 375/1440 px, apoi verificările QA la celelalte lățimi. În WebKit, avertismentele produse de injectarea stilurilor pentru screenshot și `eval` din helperul de așteptare Playwright au fost izolate de site: politica nu a fost relaxată pentru instrumentele de testare.

Gzip se aplică numai resurselor text când modulele Apache sunt disponibile. Testul real a redus bundle-ul principal de la 809.487 la 78.673 B (90,3%) și a verificat identitatea datelor după decomprimare și `Vary: Accept-Encoding`. WebP și MP4 nu sunt recomprimate HTTP; cererile Range funcționează. Cache de o zi există numai pentru bundle-urile Webflow cu versiune, fără `immutable` sau cache agresiv pentru pagini și scripturile proprii.

Cele 15 teste HTTP PHP controlate au trecut, inclusiv limitele de cereri, origin, dimensiune, adresă invalidă, destinație arbitrară, refuz și confirmare furnizor. Succesul semnifică acceptarea de către Resend, nu livrarea garantată în inbox.

[Auditul independent de securitate](security-migration-review.md) · [Activare și întreținere cPanel/CSP](hosting-migration.md).

## Confirmări juridice și de lansare

- Identitatea juridică, sediul înregistrat, CUI și ONRC: datele locale erau contradictorii, iar domeniul indicat de proprietar a răspuns HTTP 403 mediului de verificare. Nu s-au inventat identificatori.
- Temeiurile prelucrării, retenția, furnizorii și acordurile aferente trebuie validate de operator și specialistul juridic. Proprietarul a confirmat că retenția și procesul newsletterului necesită confirmare.
- Newsletterul trimite o cerere echipei; nu configurează automat audiențe, consimțământ sau campanii în Resend. Politica explică acest comportament, iar textul vizibil al formularului a fost păstrat.
- În navigarea testată nu au fost observate cookie-uri, localStorage, sessionStorage sau servicii de analytics/marketing. Nu a fost adăugat un banner fără o tehnologie opțională demonstrată; inventarul trebuie repetat după publicare și orice integrare nouă.
- Confirmați drepturile de export Webflow, licența șablonului și drepturile media. Licențele open-source sunt distribuite cu resursele locale.
- Pe hosting trebuie verificate PHP 8.2+, cURL, certificatul, modulele Apache, redirecționările și antetele publice. Configurați cheia privată și expeditorul verificat Resend în afara rădăcinii publice și testați o livrare reală.

[Confirmări juridice detaliate și surse oficiale](legal-confirmations.md) · [Configurare Resend](resend-setup.md).

## Fișiere modificate și scop

| Grup | Modificări |
|---|---|
| Cele 16 HTML din rădăcină | Resurse locale, imagini responsive și nume accesibile pentru pictograme; metadate/linkuri consolidate; texte juridice corectate numai în cele două documente |
| `script.js`, `media-resources.js` | Selectarea rezoluției imaginilor din hero fără schimbarea intervalelor și straturilor; helperul broșurii |
| `mishuscript.js` | Pictograme locale pentru branding și dezactivarea serviciului Editor; configurația IX2 păstrată |
| `styles.css` | URL-uri media optimizate și corectarea interceptării butonului de închidere al broșurii de navbar în fallback fullscreen WebKit |
| `assets/optimized/`, media existentă | Variante WebP, video optimizat, curățarea metadatelor și retragerea surselor verificate ca inutile/înlocuite |
| `assets/vendor/` | Resurse Webflow, jQuery, fonturi, loader, licențe și imagini CDN locale |
| `.htaccess` | Redirecturi, CSP, protecția directoarelor interne, gzip condițional și cache limitat |
| `scripts/` | Generare/verificare CSP, optimizare și aplicare media, verificare SEO și etichete accesibile |
| `docs/` | Inventare, dimensiuni, dovezi, licențe, pași de activare și limitări |

Proiectul este static și nu are un pipeline de build, linter sau TypeScript configurat. Au fost executate verificări de sintaxă JavaScript/PHP, validatoare proprii, verificări Git și teste reale de browser/Apache; nu se raportează un build sau type-check inexistent drept trecut.

## Teste de regresie și limite

- Referință: 96 capturi, 16 pagini × 375, 390, 768, 1024, 1440 și 1920 px, plus trace/video și inventarul IX2.
- Candidat: 78 stări, 13 pagini active × aceleași șase lățimi, pe Apache cu CSP activă și Webflow blocat. Problemele intermediare de referințe CSS și înălțime a portretelor au fost detectate și corectate; rezultatele finale includ retestele paginilor afectate.
- 18 comparații sub primul ecran: portrete About, secțiuni Corporate, carduri AB/Leisure și broșură la 390/1440 px; încadrarea se păstrează, diferența maximă măsurată a dreptunghiurilor fiind 0,156 px.
- Capturile de hero comparate după decodarea imaginilor nu arată schimbări de layout. Cele trei diferențe peste pragul de 1% al pixelilor sunt recomprimări minore ale aceleiași imagini Incentives, cu 1,13–1,30% pixeli peste pragul ales de comparare. Acesta nu reprezintă un procent universal de degradare perceptuală.
- 23 scenarii funcționale au trecut: meniuri/tastatură, hover, scroll, cursor, hero, FAQ, carduri, video, broșură, formulare simulate și timeout, inclusiv refuzul trimiterilor duplicate. Nicio cerere reală de e-mail.
- Chromium și Firefox au trecut fluxurile pe HTTPS local. WebKit a trecut meniurile/FAQ/broșura pe HTTPS; redarea video a trecut înainte și după pe HTTP cu aceeași politică CSP. Playerul nativ WebKit nu acceptă certificatul local autosemnat: redarea pe certificatul public valid rămâne un pas de lansare, nu o verificare deja trecută.
- Axe 4.10.3, același eșantion de patru pagini × două lățimi: 123 → 85 instanțe semnalate, dintre care serious/critical 55 → 17. Au fost remediate numele pictogramelor/butoanelor; rămân contrastul, ierarhia, reperele, unele controale select și un link fără nume. Culorile nu au fost schimbate pentru a respecta cerința de păstrare a identității vizuale.

## Note tehnice ale echipei — distincte de scorurile automate

Notele reprezintă judecăți argumentate asupra versiunii testate, nu procente de conformitate sau garanții. Nu sunt medii ale scorurilor Lighthouse.

| Categorie solicitată | Notă /100 | Baza evaluării și limita principală |
|---|---:|---|
| UI/UX Design | 89 | UI/UX Designer: aspectul și geometria păstrate, navigare verificată; contrastul juridic și formularea stării newsletterului rămân imperfecte |
| Frontend Architecture | 77 | Frontend Engineer: dependențe locale verificate și responsabilități separate; navbar/footer duplicat și runtime global legacy |
| Backend Architecture | 86 | Backend Engineer: validare, destinatar fix, secret privat, rate limit atomic și 15 probe; expediere sincronă, posibilă duplicare la reîncercare și activare Resend neconfirmată |
| SEO | 91 | Coordonator: 13 canonical-uri/sitemap și redirecturi testate, fără linkuri active defecte; Services nu are H1, indexarea și Search Console nu sunt validate pe domeniul public |
| Performance | 68 | Performance Engineer: reducere majoră de bytes și încărcare îmbunătățită; LCP mobil și CPU/TBT rămân puncte de urmărire, cu limitele laboratorului consemnate în măsurători |
| Security | 90 | Security Engineer: CSP efectivă, verificări backend, inventar first-party și metadate curate; configurarea reală cPanel/Resend și runtime legacy rămân limite |
| Accessibility | 82 | QA Engineer, după integrarea numelor accesibile: îmbunătățire confirmată Axe și fluxuri de tastatură; contrast, select-uri, titluri și repere rămase |
| Responsive Design | 96 | QA Engineer: șase lățimi, zero overflow și verificări media/meniuri; nu reprezintă testarea fiecărui dispozitiv fizic |
| Code Quality | 70 | Frontend Engineer: implementare verificabilă și manifest reproductibil; CSS mare, multe reguli importante/stiluri inline și markup duplicat |
| Functional Reliability | 95 | QA Engineer: 23 fluxuri reale și erori simulate; livrarea în inbox și video Safari cu certificatul public necesită verificare |
| Privacy & Compliance | 70 | Evaluarea conservatoare UI/UX-juridică, față de 76 tehnic din auditul de securitate: metadate/tracking corectate, dar confirmările juridice materiale sunt încă deschise |
| Overall Production Readiness | 78 | Coordonator: funcțiile și infrastructura locală sunt verificate; publicarea nu trebuie tratată ca aprobată înaintea confirmărilor juridice/licențelor, Resend/cPanel și verificării performanței reale |

Scorurile automate Lighthouse și condițiile de măsurare sunt consemnate separat în [raportul de performanță](media-optimization.md). Scorurile SEO automate de 100 sunt rezultate reale ale setului limitat de reguli Lighthouse pentru pagina principală, nu o evaluare integrală de 100 a SEO-ului site-ului.

## Lighthouse — măsurători automate înainte și după

Pagina principală a fost măsurată cu Lighthouse 12.8.2 și același Chromium, pe Apache local, cu profilele și throttling-ul păstrate. Referința folosește resursele originale externe și politica inițială; candidatul folosește resurse locale și compresia gzip care va fi disponibilă pe hosting dacă modulele sunt active. Ultima serie are opt navigări intercalate și contrabalansate A/B, cu procese Chrome proaspete și fără testele QA intensive în paralel. Valorile de mai jos sunt medianele a două probe pentru fiecare profil și versiune. Raportul de performanță păstrează și seria anterioară de 12 probe, variația CPU și toate rezultatele, fără a elimina probele mai slabe.

| Scor automat / metrică | Mobil înainte → după | Desktop înainte → după |
|---|---:|---:|
| Performance /100 | 52 → 60 | 68,5 → 86 |
| Accessibility /100 | 87 → 96 | 87 → 92 |
| Best Practices /100 | 96 → 96 | 96 → 96 |
| SEO /100 | 100 → 100 | 100 → 100 |
| FCP | 2,71 → 2,19 s | 0,77 → 0,84 s |
| LCP | 129,70 → 10,64 s | 21,35 → 2,38 s |
| TBT | 391 → 451,75 ms | 48,5 → 19 ms |
| Transfer | aproximativ 25,12 → 2,01 MB | aproximativ 25,22 → 2,11 MB |
| Cereri externe în candidat | 0 | 0 |

TBT mobil a crescut cu 66 și 55,5 ms în cele două perechi. Indicii CPU nu sunt identici, însă creșterea rămâne observată în ambele comparații; **nu declarăm că toate metricile s-au îmbunătățit sau că cerința de zero regresii a fost îndeplinită**. Creșterea desktop TBT din seria inițială nu s-a reprodus în seria intercalată. LCP mobil rămâne ridicat pentru hero-ul animat; timpii animațiilor nu au fost modificați pentru a obține un scor mai bun. Scorurile nu reprezintă date de teren ale utilizatorilor reali.

Raportul QA complet și legăturile către dovezile locale sunt în [verificarea independentă finală](qa-final-review.md). Configurația este pregătită pentru etapa de activare și verificare pe hosting, cu limitele juridice, de performanță și de livrare enumerate mai sus; nu reprezintă o aprobare automată a lansării.

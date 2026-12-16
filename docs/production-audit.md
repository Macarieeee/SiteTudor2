# Audit înainte de producție — 16 decembrie 2026

> Raport istoric, realizat înaintea migrării media/Webflow/CSP. Pentru starea actuală și problemele rămase, consultați [raportul final de remediere](final-remediation-report.md).

Audit realizat cu agenți separați pentru SEO, securitate, responsive, QA și backend, urmat de revizuirea integrării. Domeniu confirmat: https://avantsolutions.ro/, găzduire cPanel. Modificările sunt locale; site-ul nu a fost publicat.

## Rezultat

Au fost corectate metadatele SEO, destinațiile formularelor, probleme responsive demonstrate și navigarea mobilă. Textele vizibile, structura elementelor din pagini și referințele imaginilor au fost comparate automat cu versiunea Git inițială pentru toate cele 16 pagini. Fișierele foto/video nu au fost modificate. CSS-ul elimină două referințe de fundal inexistente și păstrează gradientele existente.

## Constatări și remedieri

| ID | Prioritate | Constatare | Rezultat |
| --- | --- | --- | --- |
| SEC-01 | Ridicată | Formularele exportate foloseau GET și configurarea proiectului Webflow din șablon; datele puteau apărea în URL în lipsa JavaScript. | POST explicit către `/api/contact.php`; handler local înaintea Webflow; integrare Resend pe server. Cheia și expeditorul trebuie configurate înainte de lansare. |
| SEC-02 | Medie | Resurse JavaScript/CSS fixe de pe CDN fără verificarea integrității. | Atribute SRI SHA-384 și CORS pentru resursele fixe; fonturile cu răspuns variabil rămân externe. |
| SEC-03 | Medie | Configurația de securitate a găzduirii nu exista în repository. | `.htaccess:9` protejează directoarele interne, `.htaccess:16` configurațiile, iar `.htaccess:27` adaugă CSP de bază; HTTPS și domeniul fără www sunt normalizate. Aplicarea reală trebuie verificată pe cPanel. |
| SEC-04 | Scăzută | O fotografie publică păstrează coordonate GPS în EXIF. | Fotografia a fost păstrată conform cerinței; coordonatele nu au fost publicate în raport. Verifică dacă localizarea este intenționat publică. |
| SEO-01 | Medie | Limba declarată și unele titluri proveneau din șablon; descrieri/canonical lipseau. | Limbă corectată, titluri specifice, descrieri din conținutul existent și canonical pentru cele 16 pagini. |
| SEO-02 | Medie | Lipsă sitemap și robots.txt; linkuri de e-mail tratate drept căi relative. | Sitemap cu 13 pagini principale/juridice, robots.txt și linkuri mailto. Sitemap folosește URL-uri absolute conform [Google Search Central](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap). |
| UI-01 | Medie | Întrebări FAQ tăiate și iconițe comprimate la anumite lățimi. | `styles.css:769`: textul se poate împacheta, iconițele își păstrează lățimea. |
| UI-02 | Medie | WELL@EXPLORE depășea ecranul la 320 px. | Regulă limitată la ecrane sub 371 px; aspectul la lățimi mai mari este păstrat. |
| UI-03 | Medie | Meniul Leisure nu se deschidea pe mobil; meniurile juridice aveau suport incomplet de tastatură. | Deschidere/închidere, Enter/Space/Escape și actualizarea stării accesibile. |

## Formulare și securitate server

`api/contact.php:102` verifică originea; câmpurile, adresele și dimensiunea cererii sunt validate pe server. `api/contact.php:64` limitează trimiterea la 5 cereri/IP/15 minute și 100 cereri/oră global, cu blocare atomică. Destinatarul este fix: office@avantsolutions.ro. `api/contact.php:122` citește configurația privată din afara rădăcinii publice. Nu se păstrează conținutul formularelor în jurnale locale. Confirmarea este afișată doar după un răspuns acceptat de Resend, nu ca dovadă a livrării în inbox.

Formularele necesită JavaScript. Fără JavaScript, endpointul refuză POST-ul de tip formular cu 415, fără a muta datele în URL. Reîncercarea după o întrerupere de conexiune poate dubla un mesaj acceptat anterior de furnizor. Newsletterul transmite cererea echipei pentru procesare; nu configurează automat o audiență sau campanii în Resend.

CSP este intenționat o protecție de bază pentru formulare, încorporare și obiecte; nu reprezintă o politică strictă împotriva XSS. Restrângerea scripturilor inline necesită inventarierea hash-urilor și testarea animațiilor. [Documentația directivei form-action](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/form-action).

## Limite și puncte rămase pentru lansare

1. Configurează cheia Resend și expeditorul verificat urmând [ghidul cPanel](resend-setup.md), apoi verifică o livrare reală. Testele locale nu trimit e-mailuri.
2. Verifică pe hosting PHP 8.2+, cURL, certificatul HTTPS, regulile Apache și redirecționarea www. Dacă există un proxy care termină TLS, adaptează detectarea HTTPS pe server pentru a evita bucle de redirecționare.
3. Fișierele `service.html`, `businesstravelmanagement2.html` și `leisuretravel.html` par variante vechi. Au fost păstrate, cu canonical propriu, și nu au fost incluse în sitemap. Excluderea din sitemap nu împiedică indexarea. Pagina demonstrativă `service.html` are suplimentar `noindex, follow`: conține text de șablon în engleză, o adresă demonstrativă și linkuri către pagini inexistente (projects, blog, utility/license). Nu au fost inventate destinații și nu au fost modificate textele sau structura. Celelalte două variante rămân indexabile până la alegerea unei politici de consolidare.
4. Documentele juridice conțin referiri la comentarii/autentificare care nu apar în acest site static. Conținutul a rămas intact; acest audit nu certifică exactitatea juridică.
5. Există imagini individuale de aproximativ 9–15 MB și clipuri video mari. Acestea pot afecta încărcarea pe mobil; nu au fost recomprimate sau înlocuite. Nu este declarată o trecere Core Web Vitals pe baza testelor locale.
6. CSS-ul, animațiile și unele fonturi/imagine rămân dependente de resurse externe Webflow/CDN. Folosirea Resend elimină dependența formularelor de serviciul Webflow, nu schimbă întregul motor vizual al site-ului.

## Verificări

- Comparație automată a textului vizibil, structurii elementelor și referințelor media: 16/16 pagini identice cu versiunea inițială, în afara codului/metadatelor tehnice.
- Sintaxă JavaScript: `node --check form-safety.js`.
- PHP: verificarea sintaxei și 15 scenarii HTTP locale cu furnizor simulat, inclusiv validare, cereri prea mari, limitare, refuz și confirmare furnizor.
- QA browser: pagini desktop/mobil, încărcarea resurselor, meniuri, newsletter și formulare cu endpoint interceptat local. Formularele au trecut cinci scenarii de integrare: eroare/reîncercare/succes și prevenirea dublării, newsletter pe homepage, newsletter în footer importat, Leisure și timeout. Toate cererile au fost interceptate local.
- Responsive: 16 pagini × 6 lățimi în Chromium, fără overflow de document; 48 scenarii focalizate în Chromium/Firefox/WebKit pentru corecțiile FAQ și WELL@EXPLORE. Bannerele about/contact comparate pixel cu pixel la 320 și 1440 px, fără diferențe după eliminarea URL-urilor inexistente.
- Nouă ținte ale butoanelor DESCOPERA reparate prin adăugarea unui ID pe containerul existent, fără schimbarea structurii.
- Navigare: atingere reală pentru deschidere/închidere/link Contact pe homepage, Leisure și ambele pagini juridice la 375 px; tastatură la 768/991 px și navigare desktop la 992 px. Butoanele broșurii verificate la 320/375/768/991/992/1440 px. Numele fișierelor media verificate și pentru diferențe de majuscule relevante pe Linux/cPanel.
- Rotația finală după integrare: 32/32 încărcări (16 pagini × 375/1440 px) HTTP 200, fără erori JavaScript, consolă, SRI sau resurse și fără overflow orizontal. Meniurile mobile prin tastatură și navigarea desktop au trecut pe toate cele 16 pagini. Video-ul About a depășit timpul alocat stării network-idle, dar DOM-ul, resursele și navigarea au trecut. Serverul local de audit a fost oprit.
- Nu s-au testat livrarea reală Resend, antetele HTTP pe hosting, configurația DNS sau reputația domeniului.

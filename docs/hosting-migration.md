# Configurarea pe cPanel pentru avantsolutions.ro

## URL-urile retrase

Regulile din `.htaccess` redirecționează înainte de normalizarea protocolului sau a domeniului. Păstrează parametrii de căutare. Fișierele sursă rămân disponibile în proiect pentru istoricul conținutului.

| URL vechi | Destinație HTTPS pe avantsolutions.ro | Corespondență editorială |
|---|---|---|
| `/service.html` | `/businessevents.html` | Lansări, conferințe, training, gale, întâlniri de afaceri și roadshow. Pagina activă acoperă și evenimente online. |
| `/businesstravelmanagement2.html` | `/businesstravelmanagement.html` | Aceeași ofertă de management al călătoriilor de afaceri. Versiunea activă detaliază mobilitatea și costurile. |
| `/leisuretravel.html` | `/leisure.html` | Pagina actuală prezintă oferta de călătorii personalizate, experiențe premium, asistență și formularul de solicitare. Textele celor două pagini diferă. |

## Activare și verificare

1. În cPanel, identifică directorul public al domeniului `avantsolutions.ro`. Salvează o copie a configurației existente în afara lui. Pentru această versiune, copiază în rădăcina publică fișierele site-ului, resursele, `api/`, `robots.txt`, `sitemap.xml` și `.htaccess`. Directoarele `.git/`, `.audit/`, `scripts/` și `docs/` sunt pentru dezvoltare.
2. Activează un certificat valid pentru domeniul principal și pentru `www`. Regulile necesită Apache 2.4 (sau un server compatibil), suport pentru `.htaccess`, `mod_rewrite` și `mod_headers`. Găzduirea trebuie să permită regulile de acces, antetele și `Options -Indexes`. În cPanel, verifică dacă redirecționările de domeniu și „Force HTTPS Redirect” adaugă un pas în fața regulilor proiectului. Pentru terminare TLS într-un proxy, cere administratorului să configureze schema HTTPS pe baza proxy-urilor de încredere.
3. Configurează PHP și expeditorul conform [ghidului Resend](resend-setup.md). Formularele folosesc JavaScript pentru a trimite JSON către `/api/contact.php`. Fără JavaScript, o trimitere HTML obișnuită nu poate fi procesată de endpoint. Dacă vizitatorul pierde conexiunea după acceptarea mesajului de către Resend, repetarea manuală poate genera o a doua solicitare.
4. Verifică fiecare URL vechi atât prin HTTP, cât și prin HTTPS, pe ambele nume de domeniu. De exemplu, `curl -sSI 'http://www.avantsolutions.ro/leisuretravel.html?src=test'` trebuie să întoarcă un singur 301 cu `Location: https://avantsolutions.ro/leisure.html?src=test`. Destinația trebuie să răspundă cu 200. Verifică și 403 pentru `/.git/config` și 404 pentru un fișier inexistent.
5. Verifică antetele unei pagini HTML cu `curl -sSI https://avantsolutions.ro/`. În browser, testează navigarea, meniul mobil, animațiile, video și formularele. Compară antetele primite din internet cu cele din `.htaccess` dacă există un CDN sau un proxy care le poate modifica.

## Întreținerea politicii CSP

`python scripts/csp-generation.py --check` verifică dacă antetul corespunde blocurilor inline actuale. După editarea unui script sau stil din HTML, rulează `python scripts/csp-generation.py` și publică paginile și `.htaccess` împreună. Hash-urile sunt sensibile inclusiv la spațiile din interiorul blocurilor. Dezactivează transformările HTML automate ale hostingului dacă rescriu aceste blocuri după generarea hash-urilor.

Pentru o integrare nouă, generează pe staging politica de observație cu `python scripts/csp-generation.py --mode report`. Aceasta păstrează protecțiile pentru obiecte, cadre, URL-ul de bază și formulare. Ascultă evenimentele `securitypolicyviolation` din fiecare pagină și verifică și consola browserului. După validare folosește `--mode enforce`. Politica permite stilurile atributelor folosite de animații. Hash-urile autorizează numai conținuturile inline inventariate în HTML și stilurile dinamice autorizate explicit. Serverul PHP contactează Resend independent de politica browserului.

## Dovezi din mediul local

- Apache 2.4.72 a servit direct regulile `.htaccess`, atât prin HTTP, cât și prin TLS. Au trecut 27 de verificări pentru răspunsuri HTTP, redirecționări și acces la fișiere. Cele 12 combinații pentru cele trei URL-uri vechi au returnat 301 către destinația finală cu parametrii de căutare intacți. Răspunsurile sunt în `.audit/backend/apache-results.json`.
- Am testat separat cazul în care copia privată a site-ului conține propriul `.htaccess`. Cele două configurații Apache de test au refuzat accesul la directorul de audit, pagina arhivată, fotografia și videoclipul din el, precum și la `docs`, `scripts` și metadatele Git. Cele 16 cereri private au primit 403, iar cele șase verificări ale paginilor și videoclipului public au primit 200. Dovezile sunt în `.audit/backend/private-directory-results.json`.
- PHP 8.4.28 a trecut verificarea de sintaxă și 15 scenarii HTTP, cu răspunsul furnizorului de e-mail simulat local. Setul acoperă trimiterea, respingerea, răspunsul fără ID și limitarea cererilor. Rezultatele sunt în `.audit/backend/php-results.json`. Configurarea din contul de găzduire și livrarea în inbox se verifică la lansare.
- În prima probă CSP, modulul de accesibilitate al runtime-ului a inserat o regulă CSS fără hash autorizat. După autorizarea exactă a regulii, toate cele 13 pagini active au trecut testul Report-Only în Chromium la 375 și la 1440 px, inclusiv derularea și mișcarea cursorului. Cele 26 de navigări au avut zero evenimente CSP, zero erori JavaScript și cereri numai către serverul local. Rezultatele sunt în `.audit/backend/csp-report.json`.
- Configurația livrată folosește antetul `Content-Security-Policy` în modul de blocare. După ultimele modificări în pagina Leisure, am repetat testul de observație pe Leisure și pe pagina principală, apoi testul de blocare pe toate cele 13 pagini la ambele lățimi. În cele 26 de probe finale au fost zero încălcări CSP și zero erori JavaScript. Dovezile sunt în `.audit/backend/csp-report-final-changes.json` și `.audit/backend/csp-enforce.json`.

## Compresia și cache-ul HTTP

Regula de compresie se aplică atunci când Apache încarcă `mod_filter` și `mod_deflate`. La lansare, verifică `Content-Encoding: gzip` și `Vary: Accept-Encoding` cu `curl -sSI -H 'Accept-Encoding: gzip' https://avantsolutions.ro/mishuscript.js`. Dacă un proxy servește Brotli, verifică și răspunsul negociat cu `Accept-Encoding: br, gzip`.

| Resursă testată pe Apache 2.4.72 | Octeți fără compresie | Octeți cu gzip | Reducere |
|---|---:|---:|---:|
| `index.html` | 73.103 | 12.730 | 82,6% |
| `styles.css` | 80.177 | 14.740 | 81,6% |
| `mishuscript.js` | 809.487 | 78.673 | 90,3% |
| `webflow.schunk.4a394eb5af8156f2.js` | 41.865 | 13.216 | 68,4% |

Conținuturile decomprimate au fost identice octet cu octet. Fișierele video și WebP au răspuns la cererile parțiale cu HTTP 206 și fără recomprimare. Rezultatele complete sunt în `.audit/backend/compression-results.json`.

Bundle-urile JavaScript Webflow cu identificator de build au `Cache-Control: public, max-age=86400`. Când modifici unul dintre aceste bundle-uri, publică-l sub un nume de versiune nou și actualizează referințele și integritatea SRI. HTML, scripturile din rădăcină și imaginile optimizate păstrează politica obișnuită de revalidare a serverului. Identificatorul din numele imaginilor optimizate derivă din numele sursei și rămâne același dacă se schimbă pixelii.

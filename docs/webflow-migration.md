# Migrarea resurselor Webflow

Site-ul folosește copia locală a CSS-ului exportat, a scripturilor Webflow și a resurselor de pe CDN. [Manifestul](webflow-localization-manifest.json) înregistrează URL-ul sursă, calea în site, dimensiunea și amprentele SHA-256. Fișierele JavaScript descărcate sunt identice cu răspunsurile CDN, iar CSS-ul păstrează regulile și schimbă adresele resurselor. Atributele `data-wf-*`, `data-w-id`, ordinea scripturilor și mecanismele de inițializare sunt păstrate.

| Resursă | Migrare |
|---|---|
| CSS Webflow DevFlow NX | Copie locală cu URL-urile pentru imagini înlocuite. Fontul de pictograme Webflow și SVG-urile încorporate pentru controale sunt servite din fișiere locale. Amprenta SRI din pagini reflectă CSS-ul rezultat. |
| JavaScript Webflow | Patru puncte de intrare și trei fișiere comune, păstrate cu numele și SRI originale. Runtime-ul Rspack așteaptă segmentele planificate (`87`, `119`, `471`, `735`), înregistrate de scripturile încărcate prin HTML, fără descărcări dinamice pentru acele segmente. |
| jQuery 3.5.1 | Copia folosită de Webflow este găzduită local, cu același SRI. Licența MIT este în `assets/vendor/jquery/LICENSE.txt`. |
| Imagini și pictograme | Referințele din HTML, `srcset`, CSS și cele două pictograme din modulul de branding se rezolvă local. |
| Google Fonts | Fonturile și subseturile WOFF2 ale foilor folosite de site, inclusiv Material Icons, sunt locale. Web Font Loader 1.6.26 este local și folosește în continuare furnizorul Google din bibliotecă, cu CSS de pe aceeași origine. Licențele sunt în `assets/vendor/fonts/licenses/` și `assets/vendor/webfontloader/LICENSE.txt`. |
| Adobe Fonts | Kitul anterior conținea doar Fraunces Variable. Nicio regulă a site-ului sau a CSS-ului Webflow nu selectează acest font. Kitul neutilizat a fost eliminat. |

Modulul Webflow Editor pentru previzualizarea de pe platformă este inactiv pe versiunea publică independentă, inclusiv la `?edit`. Formularele active folosesc acțiunea locală `/api/contact.php`; codul generic din runtime pentru Webflow Forms și Turnstile rămâne neactiv în configurația site-ului. Nu adăuga formulare fără acțiune sau atribute `data-turnstile-sitekey` fără o integrare explicită, fiindcă runtime-ul conține acele funcții generice.

## Interacțiuni

Fișierul `mishuscript.js` păstrează configurația IX2. Porțiunea de la `Webflow.require("ix2").init({` până la final are aceeași amprentă SHA-256 înainte și după migrare:

```text
ea3ba049d8e2f6e7cd38a034f4ddb89e698c012401c40c15e5546cb5ae496402
```

Configurația conține 182 de evenimente și 90 de liste de acțiuni. Cele 14 tipuri acoperă intrarea, ieșirea și progresul la derulare, mișcarea cursorului, trecerea pe deasupra elementelor și ieșirea din ele, primul și al doilea clic, deschiderea și închiderea meniului, schimbarea cadrelor în slider, activarea și dezactivarea taburilor. Timpii, valorile easing, întârzierile și ordinea secvențelor se păstrează în aceeași configurație. O parte din ținte provin din șablon și nu mai există în paginile curente.

Componente active identificate în versiunea de referință includ meniurile Webflow, taburile folosite ca FAQ pe pagina principală, sliderul testimonialelor și dropdown-ul din pagina veche de serviciu. Caruselele personalizate, cronologia aniversară, sliderul din secțiunea hero și videoclipurile de fundal rămân implementări locale. Inventarul HTML nu a identificat componente Lottie sau lightbox Webflow active.

## Verificare locală

În Chromium am încărcat cele 16 pagini la 390 și 1440 px, apoi am derulat spre finalul paginii cu domeniile Webflow blocate. Au rezultat 32 de scenarii, toate fără cereri externe, fără erori HTTP și fără erori de JavaScript. Motorul IX2 a pornit în cele 13 pagini care îl inițializează, la ambele lățimi. Pagina Leisure și cele două pagini legale au interacțiuni locale separate. Am verificat amprentele SRI din pagini și amprentele SHA-256 pentru cele 120 de intrări din manifest.

## Licențe și publicare

Ghidul Webflow permite exportul pentru planurile Workspace eligibile și găzduirea externă a fișierelor proiectului. Pentru șabloanele din Marketplace, licența de utilizare unică acoperă un singur produs/site. Directorul de lucru nu dovedește achiziția planului și a șablonului sau drepturile pentru fiecare imagine terță. Înainte de publicare, proprietarul trebuie să verifice aceste drepturi pentru site-ul Avant Solutions. [Export de cod Webflow](https://help.webflow.com/hc/en-us/articles/33961386739347-How-do-I-export-my-Webflow-site-code), [licențele șabloanelor](https://webflow.com/templates/template-licenses).

Licențele fonturilor Google sunt distribuite împreună cu fișierele. Licența Adobe Fonts pentru kituri nu include găzduirea pe propriul server. Dacă un font Adobe devine necesar din nou, folosește codul oficial Adobe sau obține licența separată furnizată de titular. [Licențiere Adobe Fonts pentru web](https://helpx.adobe.com/fonts/web/font-licensing/webfont-licensing.html).

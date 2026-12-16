# Verificare independentă înainte și după migrare

## Browser și securitate

- Referință neschimbată în 96 de stări, 16 pagini × 375, 390, 768, 1024, 1440 și 1920 px. Capturile CSS au fost completate cu urme Playwright și înregistrări WebM ale interacțiunilor, pe mobil și desktop. Toate fișierele sunt în [baseline](../.audit/qa/baseline/).
- Varianta finală în 78 de stări, 13 pagini active × aceleași șase lățimi. Am vizitat fiecare pagină pe Apache local cu CSP impus și domeniile Webflow blocate. Au răspuns HTTP 200 toate cele 78. Cumulate, navigările și eșantionul de scroll de la 1440 px au produs peste 3.700 de cereri locale, fără cereri Webflow, erori HTTP, erori JavaScript, încălcări CSP sau depășiri orizontale ale documentului. Retestările pentru imaginile din stiluri și portretele About înlocuiesc în agregat verificările refăcute. [Rezultate agregate](../.audit/qa/final/summary.json)
- Am detectat și verificat remedierea a 14 referințe CSS cu spații escapate care nu mai găseau imaginile, precum și a înălțimii portretelor About după adăugarea dimensiunilor intrinseci. Cele două rute cu imagini lipsă au trecut din nou la toate cele șase lățimi. După corecția portretelor, probele About la toate cele șase lățimi au trecut.
- Configurația IX2 din runtime este identică. Sunt 182 de evenimente, 90 de liste de acțiuni și aceleași evenimente cu ținte active pe fiecare pereche de pagini comparată. [Referință](../.audit/qa/baseline/chromium/ix2-config.json) · [Final](../.audit/qa/final/chromium/ix2-config.json)
- Am verificat trei răspunsuri HTTP 301 directe și paginile de destinație cu HTTP 200, cele 13 URL-uri din sitemap, canonicalele, ancorele și legăturile interne. Nu am urmat redirecționări spre producție. [Verificări Apache](../.audit/qa/final/deployment.json)
- După întărirea protecției Apache, accesul HTTP la copia de referință cu configurație proprie, fișierele QA, `.git`, `docs` și `scripts` a fost refuzat cu 403. Pagina publică About a rămas accesibilă cu 200.
- Textele și ordinea elementelor din corpul paginilor, excluzând scripturile și stilurile, coincid pe toate cele 11 pagini active care nu sunt documente juridice. Cele două documente juridice au modificările de conținut cerute. [Paritate HTML](../.audit/qa/final/source-parity.json)

## Interacțiuni și comparație vizuală

- Am verificat 23 de scenarii în Chromium mobil și desktop, Firefox desktop și WebKit mobil. Acestea acoperă navigarea cu tastatura și prin click, deschiderea și închiderea meniurilor, FAQ, apariția la scroll, trecerea cardurilor la scroll, hover, cursor, rotația imaginilor din hero, legătura „Descoperă”, redarea video, broșura și formularele simulate. Am verificat schimbarea `srcset` și `sizes` când se schimbă pagina broșurii și la intrarea și ieșirea din ecran complet, inclusiv alternativa CSS în WebKit. Răspunsul 503 din scenariul de formular este simulat de test, urmat de reîncercare cu succes.
- Sliderul de testimoniale și taburile de adrese sunt în comentarii în referință, fără instanțe active în browser. Nu am găsit lightbox ori Lottie active. Dropdownul din `service.html` a funcționat în referință. Acea pagină demonstrativă are acum redirecționarea cerută pentru ruta veche.
- Toate cele 18 comparații ale secțiunilor aflate sub primul ecran, la 390 și 1440 px, păstrează regulile de încadrare. Diferența maximă măsurată între dimensiunile sau pozițiile relative ale cadrelor a fost 0,156 px. Probele cuprind portretele About, rândurile Corporate Events, cardurile AB eXperiences și cardurile și broșura Leisure. [Date și capturi](../.audit/qa/final/sections/)
- În 57 din 78 de comparații ale primului ecran, cel mult 1% dintre pixeli au o diferență mai mare de 24 pe cel puțin un canal RGB. Alte 18 sunt grupate separat din cauza conținutului juridic actualizat sau a redării media. Trei capturi Incentives au între 1,13% și 1,30% pixeli peste prag, cu aceeași fotografie și încadrare la inspecția directă. Patru capturi de referință cu hero neafișat au fost recapturate după decodarea imaginii originale, la primul cadru. [Comparație](../.audit/qa/final/visual-comparison.json) · [Recapturi hero](../.audit/qa/baseline-decoded/)
- După alinierea referințelor la foaia locală de fonturi, Chromium a folosit aceleași fonturi efective și același număr de glife pe Acasă, la 390 și 1440 px, pentru titlu, butonul vizibil pe desktop și textul introductiv. Clasa `wf-active` a rămas activă. [Probă fonturi](../.audit/qa/final/font-probe.json)
- Redarea WebKit a videoclipului optimizat a trecut pe Apache HTTP, cu aceeași CSP ca în TLS. Procesul media WebKit nu redă de pe certificatul local autosemnat. Producția necesită verificarea redării cu certificatul public. Capturile Playwright din WebKit pot declanșa un mesaj CSP deoarece instrumentul inserează o foaie de stil temporară. Fluxurile fără capturi nu au produs acel mesaj. [Probă video](../.audit/qa/final/webkit-video-probe.json)

## Accesibilitate și note de specialist

Axe 4.10.3, pe patru pagini la 375 și 1440 px, a raportat 123 de elemente semnalate înainte și 85 după. Elementele semnalate cu severitate serioasă sau critică au scăzut de la 55 la 17. Au dispărut constatările pentru butoanele de trimitere fără nume. Au rămas constatări de contrast, ierarhie a titlurilor, repere semantice, etichete pentru selectoare și o legătură grafică fără nume pe desktop. Cele 21 de rezultate care cer revizuire manuală rămân de evaluat. [Axe înainte](../.audit/qa/baseline/axe.jsonl) · [Axe după](../.audit/qa/final/axe.jsonl)

| Criteriu | Notă QA | Dovezi și limite |
|---|---:|---|
| Fiabilitate funcțională | 95/100 | 23 de scenarii reprezentative și 78 de navigări finale. Livrarea reală Resend și redarea WebKit cu certificatul public rămân de verificat după lansare. |
| Afișare responsive | 96/100 | Șase lățimi testate, fără depășire orizontală și cu încadrarea păstrată în 18 probe. Testele au folosit emulare, fără o matrice de dispozitive fizice. |
| Accesibilitate | 82/100 | Teste de tastatură reușite în fluxurile acoperite și mai puține probleme axe, cu probleme serioase restante. |

Aceste note sunt evaluări tehnice bazate pe eșantion. Scorurile Lighthouse și testele backend sunt documentate separat în raportul de producție. Testele de formular ale acestei verificări au folosit date fictive și răspunsuri simulate, fără livrare externă.

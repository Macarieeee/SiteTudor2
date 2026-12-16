# Verificare independentă de securitate după migrare

Verificări realizate de Security Engineer în regim de citire; raport integrat de coordonator. Dovezile sunt locale, în `.audit/backend/` și `.audit/performance/`. Nu au fost trimise e-mailuri reale și nu au fost publicate chei sau coordonate.

## CSP și runtime

- 13 pagini active × două lățimi, pe Apache real: 26 vizite Report-Only și 26 vizite după activarea politicii restrictive, fără încălcări în seturile finale.
- Testele inițiale au identificat o regulă CSS fixă introdusă de runtime pentru focus. A fost permis hash-ul exact al acelei reguli; nu s-au adăugat permisiuni generale pentru scripturi inline sau evaluare dinamică.
- Verificare independentă suplimentară în Chromium pe Acasă, Contact, Leisure și Confidențialitate, prin HTTPS local: header CSP efectiv activ, zero evenimente CSP și zero domenii externe.
- Politica nu conține wildcard-uri, `unsafe-eval`, `unsafe-inline` pentru scripturi sau origini externe. `style-src-attr 'unsafe-inline'` rămâne excepția limitată pentru stilurile existente și transformările aplicate de IX2. Elementele style statice și regula runtime sunt autorizate prin hash-uri exacte.
- Configurația IX2 și starea de inițializare corespund referinței. Site-ul Leisure și paginile juridice nu inițializau IX2 nici înainte de migrare.
- Scriptul `scripts/csp-generation.py --check` verifică sincronizarea hash-urilor după modificări; pașii de activare și retestare sunt în [ghidul de hosting](hosting-migration.md).

Referințe: [CSP style-src-attr](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src-attr), [CSP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy).

## Date, formulare și metadate

- În scenariile independente de navigare, cookie jar, localStorage și sessionStorage au rămas goale. Formularele nu au fost trimise către servicii reale.
- Resend este apelat de server către un destinatar fix. Cele 15 teste HTTP controlate au confirmat validarea, refuzul destinatarilor arbitrar introduși de client, limitele de cereri și răspunsurile de succes/eroare simulate.
- ExifTool 13.36 a verificat setul final de 322 de imagini/video, inclusiv fișierele localizate din CDN: zero grupuri EXIF/GPS/IPTC/XMP și zero coordonate QuickTime.
- Fotografia cunoscută a fost curățată intermediar fără schimbarea pixelilor, orientării sau ICC. Varianta publică finală este însă optimizată și redimensionată în WebP: păstrează orientarea și ICC, dar pixelii ei nu sunt declarați identici cu sursa. A doua sursă GPS era un fișier QuickTime cu extensie JPG, nefolosit și retras din directorul public.
- Copia originalelor este păstrată în `.audit/baseline`, exclusă din Git și blocată de Apache. Nu publica acel director pe o găzduire care ignoră configurația Apache.

## Limite și evaluare

| Domeniu | Evaluare tehnică | Dovezi și limite |
|---|---:|---|
| Security | 90/100 | Politică restrictivă verificată, toate paginile active acoperite, validare server/rate limit și metadate curățate. Livrarea Resend, secretul configurat, certificatul și antetele de pe cPanel nu sunt validate în producție; runtime-ul vendor este legacy. |
| Privacy & Compliance | 76/100 | Metadatele sensibile eliminate, trafic/stocare verificate și documentele corectate tehnic. Identitatea operatorului, temeiurile, retenția, acordurile furnizorilor și administrarea abonărilor necesită confirmare. Aceasta nu este o certificare juridică. |

Severitate reziduală: CSP scăzută în configurația testată; GPS scăzută pentru setul publicat verificat; documentație juridică medie până la confirmările materiale. Evaluările sunt judecăți ale specialistului, nu scoruri automate și nu garanții de absență a vulnerabilităților.

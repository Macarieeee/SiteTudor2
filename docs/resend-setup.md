# Formularele Avant Solutions pe cPanel

1. Selectează PHP 8.2 sau mai recent pentru domeniu și activează extensia cURL. Copiază folderul `api` în aceeași rădăcină publică în care publici `index.html`.
2. În Resend, verifică domeniul expeditorului folosind înregistrările DNS afișate în cont. Creează o cheie cu permisiunea de trimitere pentru acel domeniu. [Configurarea domeniului în Resend](https://resend.com/docs/dashboard/domains/introduction)
3. Creează `avant-resend.php` în directorul părinte al rădăcinii publice. Pentru o instalare standard în `/home/UTILIZATOR/public_html`, fișierul privat se află la `/home/UTILIZATOR/avant-resend.php`. Setează permisiunea la `0600` când PHP rulează sub utilizatorul contului. Completează local valorile din exemplul de mai jos. Poți folosi și variabilele de mediu PHP `RESEND_API_KEY` și `RESEND_FROM_EMAIL`.

```php
<?php
return [
    'api_key' => '',
    'from_email' => '',
];
```

4. Verifică dacă PHP are acces la un director temporar cu drept de scriere și poate efectua conexiuni HTTPS către `api.resend.com`. Funcția de limitare permite cinci cereri valide din aceeași adresă în 15 minute și maximum 100 pe oră pentru întregul site. Folosește IP-ul primit de PHP în `REMOTE_ADDR`. Dacă găzduirea utilizează un proxy, administratorul trebuie să configureze restaurarea IP-ului clientului de la proxy-urile de încredere.
5. După activare, trimite o solicitare de probă din site. Confirmă că Resend o marchează ca livrată și că ajunge la `office@avantsolutions.ro`. Un răspuns HTTP 200 al formularului indică acceptarea mesajului de către Resend. Răspunsurile și erorile de livrare pot fi verificate în cont. Solicitările din formularul de newsletter sunt trimise aceleiași echipe pentru procesarea abonării. [API-ul Resend de trimitere](https://resend.com/docs/api-reference/emails/send-email)

Endpointul primește `POST /api/contact.php` de la originea `https://avantsolutions.ro`, cu tipul `application/json`. Un formular de contact folosește `{"kind":"contact","fields":{"Name-3":"…","Email":"…","field":"…","field-2":"…"}}`. Formularul de newsletter folosește `{"kind":"newsletter","fields":{"name-2":"…"}}`. Răspunsul conține `{"ok":true}` după acceptare. Erorile folosesc `{"ok":false}`; codul 422 indică date nevalide, 429 limita de frecvență, iar 503 o problemă de configurare, de disponibilitate sau de trimitere.

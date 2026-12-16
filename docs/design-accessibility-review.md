# Revizuire UI/UX și accesibilitate

Fluxurile evaluate pornesc din pagina principală și lista de servicii, apoi urmăresc navigarea către informațiile juridice și formularul de contact. Revizuirea folosește designul curent drept referință. Politica și termenii păstrează ierarhia vizuală cu titlu principal, introducere și articole, iar politica de cookie-uri se află în pagina de confidențialitate.

## Constatări pentru accesibilitate

| Prioritate | Dovezi | Impact și soluție de evaluat |
|---|---|---|
| Medie | Linkurile din `.privacy-content` au culoarea `#e7523f`, dimensiunea de 17 px și fundalul alb, cu raport calculat de **3,70:1**. Regula era prezentă în CSS-ul de referință. | Pragul AA pentru text normal este 4,5:1. O nuanță din paleta de brand cu luminanță mai joasă și un indicator vizibil de link ar trata problema într-o revizie vizuală autorizată. [WCAG 2.2, 1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum) |
| Scăzută | `services.html` are titlul principal vizibil „Vezi Serviciile Noastre” marcat cu `h2.services-title` și nu conține `h1`. Constatarea este prezentă și în versiunea inițială. | Ierarhia logică a titlurilor poate fi îmbunătățită prin promovarea semantică a acestui titlu, cu stiluri și interacțiuni verificate separat. [WCAG 2.2, 1.3.1 și 2.4.6](https://www.w3.org/TR/WCAG22/#info-and-relationships) |
| Medie | În versiunea de referință, linkul siglei și linkurile pictogramelor sociale de pe paginile eșantionate nu au text vizibil, etichetă ARIA sau alternativă textuală a imaginii. Pe homepage și Services lipsește reperul `main`. | Nume accesibile pentru linkurile prin imagini și un reper `main` pentru conținutul principal ar ușura orientarea cu cititoare de ecran. [WCAG 2.2, 2.4.4 și 4.1.2](https://www.w3.org/TR/WCAG22/#link-purpose-in-context) |
| Medie | Descrierea newsletterului din subsol promite abonare, iar backendul transmite echipei o solicitare pentru procesare ulterioară. Politica actualizată descrie acest pas. | Alinierea microcopy-ului formularului cu fluxul confirmat de operator ar reduce incertitudinea privind starea înscrierii. |
| Medie | Paginile juridice preiau navigarea și subsolul prin JavaScript. Documentele au fost accesibile pentru citire directă, iar navigarea necesită încărcarea scriptului și a documentului de origine. | Verificarea cu rețea restrictivă și politica CSP trebuie să includă preluarea subsolului și accesul la formularul importat. |

## Verificare în browser

Am măsurat în Chromium homepage, Services și cele două documente juridice la 375, 390, 768, 1024, 1440 și 1920 px, comparând copia inițială cu versiunea localizată. În fiecare versiune au trecut toate cele 24 de verificări de lățime. Am repetat cele 24 de verificări pe versiunea localizată cu domeniile Webflow blocate. Toate răspunsurile au fost HTTP 200 și nu s-au observat excepții JavaScript sau cereri externe.

Titlurile, stilurile de text, lățimile și spațierile juridice comparate au fost identice. Geometria și stilurile secțiunilor de început au coincis în cele 24 de comparații. Secțiunile de început ale celor două pagini juridice au produs capturi PNG identice la 375 și 1440 px, verificat prin SHA-256. Antetul homepage la 1440 px a avut o diferență temporară de 1,8–2,6 px pe verticală imediat după redimensionare. La încărcare nouă cu lățime fixă și așteptare de 2 secunde, ambele versiuni au raportat aceeași poziție și mărime a navigării, la y = 10 px. Conținutul juridic actualizat schimbă în mod intenționat lungimea articolelor. Prima oprire prin Tab este vizibilă pe linkul siglei la 375 px. Dovezile din Chromium sunt în `.audit/design/`.

## Evaluări ale specialistului

Actualizare de integrare: după evaluarea de mai jos, coordonatorul a adăugat nume accesibile linkurilor siglei, pictogramelor sociale și butoanelor de trimitere fără text. Nu s-au schimbat elementele vizibile. Aceste remedieri sunt verificate în auditul QA final; constatările despre contrast, repere și ierarhia titlurilor rămân. Notele de mai jos consemnează momentul evaluării specialistului, iar raportul final separă evaluarea actualizată de scorurile automate.

Aceste note sintetizează observațiile punctuale din browser și din cod. Lighthouse și testele QA independente sunt raportate separat.

| Dimensiune | Notă | Justificare |
|---|---:|---|
| UI/UX Design | 89/100 | Fidelitatea aspectului la punctele comparate 30/30. Navigarea și adaptarea 23/25, cu antetul juridic dependent de încărcarea scriptului. Ierarhia și lizibilitatea 22/25, cu linkuri juridice cu contrast redus și ierarhia incompletă din Services. Comunicarea stării 14/20, deoarece răspunsul din newsletter sugerează înregistrarea abonării înainte de procesarea cererii. |
| Accesibilitate | 77/100 | Ierarhie și repere 18/25, nume și semantică interactive 18/25, contrast 16/20, tastatură și focus 19/20 pentru verificările observate, profunzimea verificărilor 6/10. Identificatorii lipsă din referință și contrastul linkurilor reduc nota. |
| Privacy & Compliance | 70/100 | Fidelitatea descrierii fluxurilor 23/25, claritatea drepturilor și contactului 18/20, stocarea și furnizorii tehnici 16/20, confirmările juridice 5/20, starea verificărilor de producție 8/15. Identitatea operatorului, temeiurile, păstrarea datelor, procedura de marketing și configurarea efectivă a găzduirii rămân de confirmat. |

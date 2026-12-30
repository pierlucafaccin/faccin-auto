# Sito Faccin Auto

Sito statico (HTML, nessun server) pensato per GitHub Pages con dominio `www.faccinauto.it`.

## 1. Dominio su Aruba
1. Acquista **solo il dominio** `faccinauto.it`: non serve un piano di hosting Aruba.
2. Intestalo alla ditta (Faccin Auto di Massimo Faccin, con P.IVA), così il dominio è dell’attività.
   Poi su GitHub (icona del profilo → Settings → Pages → Add a domain) verifica `faccinauto.it` con il record TXT che ti viene indicato: così nessun altro può usare il dominio su GitHub Pages.
3. Nel pannello Aruba apri **Gestione DNS** del dominio e imposta:

| Tipo | Nome | Valore |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | pierlucafaccin.github.io |

Elimina eventuali record A o CNAME già presenti per `@` e `www` (pagina di parcheggio Aruba).

## 2. GitHub Pages
1. Quando i DNS sono attivi lancia `python scripts/vai_in_produzione.py` e fai commit e push: cambia gli indirizzi, toglie il blocco a Google e crea il file `CNAME`. Non farlo prima, o il sito di prova smette di funzionare.
2. Settings → Pages → Custom domain: `www.faccinauto.it` → attendi la verifica DNS → spunta **Enforce HTTPS**.
3. `faccinauto.it` senza www viene reindirizzato automaticamente.

## 3. Google
- **Search Console**: aggiungi la proprietà `faccinauto.it` (verifica con record TXT su Aruba) e invia `https://www.faccinauto.it/sitemap.xml`.
- **Profilo dell’attività Google**: imposta il sito web su `https://www.faccinauto.it`. È la cosa che conta di più per la ricerca locale.
- **Link recensione**: Profilo → Chiedi recensioni → copia il link e incollalo in `index.html` nella riga `const GOOGLE_REVIEW_URL = ...`.

## 4. Usato in salone
1. Carica le foto in `img/usato/` (formato orizzontale 4:3, idealmente larghe 1200 px; vanno bene anche JPG).
2. Modifica `usato.json` (su GitHub: apri il file → matita → Commit). Ogni auto:

```json
{
  "id": "panda-2018-bianca",
  "marca": "Fiat",
  "modello": "Panda",
  "versione": "1.2 Easy",
  "anno": 2018,
  "km": 62000,
  "alimentazione": "Benzina",
  "cambio": "Manuale",
  "potenza": "69 CV",
  "colore": "Bianco",
  "porte": 5,
  "descrizione": "Unico proprietario, tagliandi regolari.",
  "foto": ["img/usato/panda-2018-1.jpg", "img/usato/panda-2018-2.jpg"],
  "stato": "disponibile"
}
```

- `stato`: `disponibile`, `riservata` (mostra il bollino) o `venduta` (l’auto sparisce dal sito).
- Ogni auto ha un suo link, `https://…/#auto-` seguito dall’`id`: apre direttamente la scheda e si può mandare a un cliente. Non cambiare l’`id` dopo averlo condiviso.
- Le auto sono separate da una virgola. Con la lista vuota (`"auto": []`) il sito mostra “In arrivo”.
- Il sito si aggiorna da solo dopo circa un minuto dal commit.

### Cataloghi Suzuki
Sono in `cataloghi/`. Quando esce un’edizione nuova sostituisci il PDF tenendo **lo stesso nome** (`swift-hybrid.pdf`, `vitara-hybrid.pdf`, `s-cross-hybrid.pdf`, `e-vitara.pdf`, `across-plug-in.pdf`): i link restano validi. Prima controlla che non ci siano prezzi.

## 5. Storia (foto d’epoca)
1. Carica le foto in `img/storia/` (orizzontali, larghe circa 1200 px; vanno bene JPG scansionati).
2. In `storia.json`, nella tappa giusta, aggiungi a `"foto"` qualcosa come `{"src": "img/storia/san-quirico-1.jpg", "alt": "Il piazzale di San Quirico negli anni ’70"}`.
3. Una tappa può avere un video al posto delle foto: `"video": {"src": "img/storia/nome.mp4", "poster": "img/storia/nome.webp", "alt": "Descrizione"}`. Il video si carica solo quando qualcuno preme "Guarda il video".

Colori all’inizio di `index.html` (`--navy` del logo, `--red`). Il carattere è Libre Franklin, in `fonts/`.

## 6. Recensioni automatiche (facoltativo)
Una GitHub Action (`.github/workflows/recensioni.yml`) aggiorna ogni giorno `reviews.json` con valutazione media, numero di recensioni e le recensioni che Google rende disponibili.
1. Google Cloud Console → nuovo progetto → abilita **Places API (New)** → crea una chiave API e limitala a quella sola API.
2. GitHub → Settings → Secrets and variables → Actions → nuovo secret `GOOGLE_PLACES_API_KEY`.
3. Actions → “Aggiorna recensioni Google” → Run workflow. Il log stampa il Place ID: salvalo nel secret `GOOGLE_PLACE_ID`.

Limiti: Google restituisce al massimo 5 recensioni, scelte da lui; le altre restano quelle scritte a mano in `index.html` (`RECENSIONI`). Le nuove compaiono in testa al carosello.

## 7. Privacy
`privacy.html` è una base da far controllare. Completa **REA** e **PEC** (sono nella visura camerale) togliendo il commento nel file.

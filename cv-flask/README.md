# CV Flask

Un sito CV a una pagina, fatto con Flask. I contenuti (nome, esperienze,
competenze, ecc.) sono tutti in `app.py`, nel dizionario `CV` — modifica
quello per personalizzarlo, non serve toccare l'HTML.

## Come avviarlo

1. Crea un ambiente virtuale (consigliato):

   ```
   python3 -m venv venv
   source venv/bin/activate      # su Windows: venv\Scripts\activate
   ```

2. Installa le dipendenze:

   ```
   pip install -r requirements.txt
   ```

3. Avvia il server:

   ```
   python app.py
   ```

4. Apri il browser su **http://127.0.0.1:5000**

## Struttura del progetto

```
cv-flask/
├── app.py                  # dati del CV + route Flask
├── requirements.txt
├── templates/
│   └── index.html          # struttura HTML (usa Jinja2 per i dati)
└── static/
    └── css/
        └── style.css       # stile della pagina
```

## Personalizzazione

- **Contenuti**: modifica il dizionario `CV` in `app.py`.
- **Colori**: le variabili colore sono in cima a `static/css/style.css`
  (`:root { --paper: ...; --ink: ...; --rust: ...; --teal: ...; }`).
- **Font**: caricati da Google Fonts nel tag `<head>` di `templates/index.html`
  (Fraunces per i titoli, Inter per il testo).
- **Stampa**: la pagina ha già uno stile `@media print` di base, così chi la
  visita può stamparla o salvarla come PDF direttamente dal browser.

## Prossimi passi possibili

- Aggiungere una route `/cv.pdf` che genera un PDF scaricabile (es. con `weasyprint`).
- Mettere online il sito con un servizio come Render, Railway o PythonAnywhere.
- Aggiungere una sezione "Progetti" con link a repository o demo.

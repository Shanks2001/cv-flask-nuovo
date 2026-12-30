from flask import Flask, render_template

app = Flask(__name__)

CV = {
    "nome": "Giovanni Tamborrino",
    "ruolo": "Sviluppo software",
    "citta": "Leporano, Puglia, Italia",
    "email": "tamborrinog6@gmail.com",
    "telefono": "+39 392 466 7154",
    "linkedin": "www.linkedin.com/in/giovanni-tamborrino-0a2015434/",
    "github": "github.com/Shanks2001",
    "sommario": (
        "Mi sono laureato in Informatica e mi piace capire come viaggiano i dati e dove un sistema può "
        "rompersi. Programmo in Python, C, C++, PHP e JavaScript e uso la programmazione a oggetti, in "
        "Python nella tesi e in PHP con Laravel. Lavoro con database relazionali e SQL, uso Git e GitHub "
        "e ho sviluppato siti e piattaforme web con HTML, CSS e JavaScript. Ho studiato Ingegneria del Software"
        " e Basi di Dati. Cerco un percorso di formazione con affiancamento in cui imparare nuove tecnologie "
        "e il mondo del Digital Industrial, e sono disponibile a trasferirmi "
    ),
    "certificazioni": [
        {"nome": "Agents and Workflows", "ente": "OpenAI", "data": "Rilasciata a dicembre 2026, scade a giugno 2027",
         "id": "203335977", "link": "https://oaiacademy.credential.net/73da3dd3-aa55-43eb-b8ee-e8016f96ad4e"},
        {"nome": "Claude Academy: AI Fluency, Framework and Foundations", "ente": "Anthropic",
         "data": "Rilasciata a dicembre 2026", "id": "f0a8290e7ea7266b9ef044b23a5934ff", "link": ""},
    ],
    "progetti": [
        {
            "nome": "Cavaleri_della_tastiera",
            "periodo": "2024",
            "link": "github.com/Shanks2001/Cavaleri_della_tastiera-main",
            "descrizione": [
                "Mini gioco a quiz, con domande a scelta multipla e a risposta aperta, pensato per aiutare "
                "ad apprendere le basi del linguaggio C.",
                "Progetto sviluppato interamente in C.",
            ],
        },

       {
           "nome": "Progetto-PPM",
           "periodo": "2024",
           "link": "github.com/Progetto-PPM/Progetto",
            "descrizione": [
                "Sito web che promuove l'apprendimento dei pianeti tramite audio, immagini tridimensionali "
                "e giochi educativi.",
                "Sviluppato in HTML, CSS e JavaScript.",
            ],
        },

        {
            "nome": "RetiCalc-2526-ITPSUniba-G4",
            "periodo": "2025",
            "link": "github.com/Shanks2001/RetiCalc-2526-ITPSUniba-G4",
            "descrizione": [
                "Applicazione client-server per il calcolo remoto, con implementazioni sia TCP che UDP "
                "(compilazione: gcc tcp_server.c -o tcp_server, gcc tcp_client.c -o tcp_client; stessa "
                "procedura per i file UDP).",
                "Sviluppato interamente in linguaggio C.",
            ],
        },

           {
           "nome": "Repository-PPW",
           "periodo": "2025",
           "link": "github.com/Cicciolox04/Repository-PPW",
            "descrizione": [
                "Piattaforma per ricercatori che permette di caricare file, pianificare il proprio lavoro, "
                "creare gruppi di lavoro e comunicare gli aggiornamenti apportati.",
                "Sviluppato in PHP con il framework Laravel (template engine Blade).",
            ],
        },  
        {"nome": "Progetto-Sicurezza", "periodo": "2025", "link": "github.com/Shanks2001/Progetto-sicurezza",
         "descrizione": ["Penetration test white-box su un'app Laravel 10 seguendo la Cyber Kill Chain: "
                         "RCE tramite bypass dell'upload (CVE-2025-27515), esfiltrazione e rimedi."]},
        {"nome": "Tesi di laurea", "periodo": "2026", "link": "github.com/Shanks2001/tsk-it2-Fuzzy-GA2",
         "descrizione": ["Studio di come cambiano le spiegazioni di un sistema fuzzy TSK Interval Type-2, con regole "
                         "apprese da un algoritmo genetico, al variare della feature selection."]},
    ],
    "istruzione": [
        {
            "titolo": "Laurea in Informatica e Comunicazione Digitale",
            "istituto": "Università degli Studi di Bari",
            "periodo": "2023 — 2026",
            "tesi": "Analisi e utilizzo della libreria PyIT2FLS per modellazione di insieme Fuzzy di tipo 2",
        },
    ],
    "competenze": {
        "Linguaggi": ["Python", "SQL", "JavaScript", "C", "C++", "PHP"],
        "Framework": ["Flask", "Laravel", "Strapi"],
        "Strumenti": ["Docker", "Git", "GitHub", "SQLite", "Laragon"],
    },
    "lingue": [
        {"nome": "Italiano", "livello": "Madrelingua"},
        {"nome": "Inglese", "livello": "B1"},
    ],
}


@app.route("/")
def index():
    progetti = sorted(CV["progetti"], key=lambda p: p["periodo"], reverse=True)
    return render_template("index.html", cv=CV, progetti=progetti)


if __name__ == "__main__":
    app.run(debug=True)

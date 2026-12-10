# Local pages (regions, cities), new sectors and the "RT prestanome" page.
# Only Lombardia and Emilia-Romagna (founder's choice, Dec 2026). Facts limited to what the rest of the
# site already states: telematic procedures, on-site visits in these two regions, 30 days to replace an RT.
from layout import *

REGIONI = {
    "lombardia": {"nome": "Lombardia", "citta": ["milano", "monza", "lodi", "cremona", "bergamo"]},
    "emilia-romagna": {"nome": "Emilia-Romagna", "citta": ["parma", "piacenza", "reggio-emilia", "modena", "bologna"]},
}

CITTA = {
    "milano": ("Milano", "Milano", "lombardia"),
    "monza": ("Monza", "Monza e della Brianza", "lombardia"),
    "lodi": ("Lodi", "Lodi", "lombardia"),
    "cremona": ("Cremona", "Cremona", "lombardia"),
    "bergamo": ("Bergamo", "Bergamo", "lombardia"),
    "parma": ("Parma", "Parma", "emilia-romagna"),
    "piacenza": ("Piacenza", "Piacenza", "emilia-romagna"),
    "reggio-emilia": ("Reggio Emilia", "Reggio Emilia", "emilia-romagna"),
    "modena": ("Modena", "Modena", "emilia-romagna"),
    "bologna": ("Bologna", "Bologna", "emilia-romagna"),
}

SETTORI_LINK = [
    ("/settori/autospurghi/", "Autospurghi"),
    ("/settori/edilizia-demolizioni-strade/", "Edilizia e macerie"),
    ("/settori/traslochi-sgomberi/", "Sgomberi e traslochi"),
    ("/settori/plastiche-agricole/", "Raccolta plastiche agricole"),
    ("/settori/verde-giardinaggio/", "Verde e giardinaggio (conto terzi)"),
]

def _settori_html():
    return "".join(f'<a class="card" href="{u}"><h3>{t}</h3><span class="more">Vedi →</span></a>' for u, t in SETTORI_LINK)

def _btn_prezzo(cls=""):
    return f'<a class="btn btn-call {cls}" href="/preventivo/">Calcola il prezzo in 2 minuti</a>'

def _passi():
    return '''<div class="steps">
      <div class="step"><div><h3>Calcoli il prezzo online</h3><p>Cinque domande, confermi l'email e vedi subito attivazione e canone, tutto compreso.</p></div></div>
      <div class="step"><div><h3>Firmi il contratto online</h3><p>Niente carta: leggi, firmi con un codice via email e mi mandi i documenti dall'area clienti.</p></div></div>
      <div class="step"><div><h3>Presento io la pratica</h3><p>Domanda all'Albo, nomina come Responsabile Tecnico, codici EER e mezzi. Ti avviso quando la Sezione regionale decide.</p></div></div>
      <div class="step"><div><h3>Ti seguo ogni mese</h3><p>Scadenze, avvisi normativi, RENTRI e FIR digitale. Rispondo su WhatsApp in giornata.</p></div></div>
    </div>'''

def regione(slug):
    r = REGIONI[slug]
    nome = r["nome"]
    path = f"/responsabile-tecnico/{slug}/"
    items = [("Home", "/"), (f"Responsabile Tecnico {nome}", path)]
    faqs = [
        (f"A quale Sezione dell'Albo va la domanda in {nome}?",
         f"Alla Sezione regionale {nome} dell'Albo Nazionale Gestori Ambientali, quella della regione dove ha sede l'impresa. La domanda è telematica: la preparo e la presento io."),
        ("Devi venire in sede?",
         f"Per la parte documentale no: Albo, RENTRI e FIR sono tutti online. In {nome} posso anche venire in sede quando serve, per esempio per vedere i mezzi."),
        ("Quanto costa?",
         "Rispondi a cinque domande sul sito e vedi subito il prezzo, tutto compreso. Gli oneri pubblici dell'Albo sono a carico dell'impresa e li indico sempre a parte."),
    ]
    citta = "".join(f'<a class="card" href="/responsabile-tecnico/{c}/"><h3>{CITTA[c][0]}</h3><span class="more">Vedi →</span></a>' for c in r["citta"])
    b = page_hero(items, f"Responsabile Tecnico Ambientale in {nome}",
                  f"Seguo imprese di trasporto rifiuti in conto terzi in {nome}: iscrizione all'Albo in Categoria 4, incarico di Responsabile Tecnico, RENTRI e FIR digitale.",
                  True, f"Ciao Octavian, ho un'impresa in {nome} e mi serve un Responsabile Tecnico. ") + f'''
<section class="s"><div class="wrap split">
  <div><h2 class="t">Come lavoriamo</h2>{_passi()}<div class="cta-row mt-2">{_btn_prezzo()}</div></div>
  <div>{faq_html(faqs)}</div>
</div></section>
<section class="s white"><div class="wrap"><h2 class="t">Città che seguo in {nome}</h2><div class="grid g3">{citta}</div>
<h2 class="t mt-3">Settori</h2><div class="grid g3">{_settori_html()}</div></div></section>
{cta_band(f"Hai un'impresa in {nome}?", "Calcola il prezzo online o scrivimi: ti rispondo in giornata.", f"Ciao Octavian, ho un'impresa in {nome}. ")}
'''
    return page(path, f"Responsabile Tecnico Ambientale {nome} | Iscrizione Albo Cat. 4",
                f"Responsabile Tecnico esterno per imprese di trasporto rifiuti in {nome}: iscrizione all'Albo Gestori Ambientali in Categoria 4, RENTRI e FIR digitale. Prezzo subito online.",
                b, [breadcrumb_schema(items), faq_schema(faqs)])

def citta(slug):
    nome, provincia, reg = CITTA[slug]
    rnome = REGIONI[reg]["nome"]
    path = f"/responsabile-tecnico/{slug}/"
    items = [("Home", "/"), (f"Responsabile Tecnico {rnome}", f"/responsabile-tecnico/{reg}/"), (nome, path)]
    faqs = [
        (f"Ho un'impresa in provincia di {provincia}: a chi va la domanda?",
         f"Alla Sezione regionale {rnome} dell'Albo Nazionale Gestori Ambientali. È tutto telematico: preparo io la domanda e ti avviso quando la Sezione decide."),
        ("Trasporto rifiuti di altre imprese: mi serve l'RT?",
         "Sì: per il trasporto di rifiuti in conto terzi serve l'iscrizione all'Albo in Categoria 4 (5 per i rifiuti pericolosi), con un Responsabile Tecnico."),
        ("Trasporto solo i rifiuti che produco io: mi serve l'RT?",
         "Di solito no: chi trasporta solo i propri rifiuti si iscrive in Categoria 2-bis, che non richiede il Responsabile Tecnico. Se hai dubbi sul tuo caso, scrivimi e lo verifichiamo."),
        (f"Vieni anche a {nome}?",
         f"Sì, in {rnome} posso venire in sede quando serve. Per tutto il resto lavoriamo online e su WhatsApp, con risposta in giornata."),
    ]
    vicine = "".join(f'<a href="/responsabile-tecnico/{c}/">{CITTA[c][0]}</a> · ' for c in REGIONI[reg]["citta"] if c != slug).rstrip(" · ")
    b = page_hero(items, f"Responsabile Tecnico Ambientale a {nome}",
                  f"Hai un'impresa di trasporto rifiuti a {nome} o in provincia? Ti iscrivo all'Albo in Categoria 4, divento il tuo Responsabile Tecnico e ti seguo su RENTRI, FIR digitale e scadenze.",
                  True, f"Ciao Octavian, ho un'impresa a {nome} e mi serve un Responsabile Tecnico. ") + f'''
<section class="s"><div class="wrap split">
  <div><h2 class="t">Come lavoriamo</h2>{_passi()}<div class="cta-row mt-2">{_btn_prezzo()}</div></div>
  <div>
    <div class="card"><h3>Per chi è</h3><p>Imprese e ditte individuali di {nome} e provincia che trasportano rifiuti per conto di altri: autospurghi, edilizia e macerie, sgomberi e traslochi, raccolta di plastiche agricole, manutenzione del verde.</p>
      <h3 class="mt-2">Hai già un RT ma non ti segue?</h3><p>Puoi cambiarlo quando vuoi: <a href="/cambiare-responsabile-tecnico-prestanome/">come lasciare un RT prestanome</a>.</p></div>
  </div>
</div></section>
<section class="s white"><div class="wrap narrow">{faq_html(faqs)}
<p class="mt-2 small muted">Seguo anche: {vicine}. Tutta la regione: <a href="/responsabile-tecnico/{reg}/">Responsabile Tecnico in {rnome}</a>.</p></div></section>
{cta_band(f"Hai un'impresa a {nome}?", "Calcola il prezzo online o scrivimi: ti rispondo in giornata.", f"Ciao Octavian, ho un'impresa a {nome}. ")}
'''
    return page(path, f"Responsabile Tecnico Ambientale {nome} | Iscrizione Albo Gestori Ambientali",
                f"Responsabile Tecnico esterno a {nome} e provincia per il trasporto rifiuti in conto terzi: iscrizione all'Albo in Categoria 4, RENTRI e FIR digitale. Prezzo subito online.",
                b, [breadcrumb_schema(items), faq_schema(faqs)])

PLASTICHE_FAQ = [
    ("Raccolgo teli e film agricoli dalle aziende agricole: mi serve l'Albo?",
     "Sì: se trasporti rifiuti prodotti da altri, cioè dalle aziende agricole, ti serve l'iscrizione all'Albo in Categoria 4 con un Responsabile Tecnico."),
    ("Quali codici EER si usano?",
     "Per teli e film plastici di solito 02 01 04 (rifiuti plastici, esclusi gli imballaggi); per gli imballaggi in plastica 15 01 02. I contenitori con residui di sostanze pericolose, come i fitofarmaci, hanno l'asterisco (15 01 10*): servirebbe la Categoria 5. I codici li scegliamo insieme in base a cosa raccogli davvero."),
    ("Dove conferisco?",
     "A impianti autorizzati per quei codici. Prima di ogni nuovo impianto verifico l'autorizzazione, come deve fare l'RT."),
]

def settore_plastiche():
    path = "/settori/plastiche-agricole/"
    items = [("Home", "/"), ("Settori", path), ("Plastiche agricole", path)]
    b = page_hero(items, "Raccolta e trasporto di plastiche agricole",
                  "Raccogli teli, film e imballaggi in plastica dalle aziende agricole? Ti iscrivo all'Albo in Categoria 4, divento il tuo Responsabile Tecnico e ti seguo su codici EER e FIR digitale.",
                  True, "Ciao Octavian, raccolgo plastiche agricole per conto delle aziende. ") + f'''
<section class="s"><div class="wrap split">
  <div><h2 class="t">Cosa seguo</h2><ul class="check-list">
    <li>Iscrizione in Categoria 4 con i codici che ti servono davvero</li>
    <li>Attestazione di idoneità dei mezzi</li>
    <li>Verifica degli impianti di destinazione per ogni codice</li>
    <li>FIR digitale anche dal telefono dell'autista</li>
    <li>Avvisi su scadenze e novità normative</li></ul>
    <div class="cta-row mt-2">{_btn_prezzo()}</div></div>
  <div class="card"><h3>Solo trasporto per conto terzi</h3><p>Questa pagina riguarda chi raccoglie le plastiche prodotte da altre aziende. Se un'azienda agricola trasporta solo i propri rifiuti, di solito basta la Categoria 2-bis, che non richiede il Responsabile Tecnico.</p></div>
</div></section>
<section class="s white"><div class="wrap narrow">{faq_html(PLASTICHE_FAQ)}</div></section>
{cta_band()}
'''
    return page(path, "Trasporto plastiche agricole conto terzi | Albo Cat. 4 e Responsabile Tecnico",
                "Raccolta e trasporto di teli, film e imballaggi plastici agricoli per conto terzi: iscrizione all'Albo in Categoria 4, Responsabile Tecnico, codici EER e FIR digitale.",
                b, [breadcrumb_schema(items), faq_schema(PLASTICHE_FAQ)])

VERDE_FAQ = [
    ("Faccio manutenzione del verde: mi serve l'RT?",
     "Dipende da chi è il produttore dei rifiuti che trasporti. Se trasporti sfalci e potature prodotti da altri, in conto terzi, ti serve la Categoria 4 con un Responsabile Tecnico. Se trasporti solo i rifiuti che produci tu con la tua attività, di solito basta la Categoria 2-bis, senza RT. Scrivimi e verifichiamo il tuo caso prima di iscriverti."),
    ("Quale codice EER si usa per sfalci e potature?",
     "Di solito 20 02 01 (rifiuti biodegradabili). Lo confermiamo in base a dove nascono i rifiuti e a quale impianto li porti."),
    ("Dove li porto?",
     "A impianti di compostaggio o di recupero autorizzati per quel codice. Verifico io l'autorizzazione dell'impianto."),
]

def settore_verde():
    path = "/settori/verde-giardinaggio/"
    items = [("Home", "/"), ("Settori", path), ("Verde e giardinaggio", path)]
    b = page_hero(items, "Verde e giardinaggio: trasporto di sfalci e potature per conto terzi",
                  "Trasporti sfalci e potature prodotti da altri? Ti serve l'Albo in Categoria 4 con un Responsabile Tecnico. Se trasporti solo i rifiuti che produci tu, prima verifichiamo: spesso basta la Categoria 2-bis.",
                  True, "Ciao Octavian, lavoro nel verde e trasporto sfalci e potature. ") + f'''
<section class="s"><div class="wrap split">
  <div><h2 class="t">Cosa seguo</h2><ul class="check-list">
    <li>Verifica iniziale: conto terzi (Cat. 4) o propri rifiuti (Cat. 2-bis)</li>
    <li>Iscrizione in Categoria 4 e incarico di Responsabile Tecnico</li>
    <li>Attestazione di idoneità dei mezzi</li>
    <li>Verifica degli impianti di destinazione</li>
    <li>FIR digitale anche dal telefono</li></ul>
    <div class="cta-row mt-2">{_btn_prezzo()}</div></div>
  <div class="card"><h3>Non ti vendo un RT che non ti serve</h3><p>Se dalla verifica risulta che ti basta la Categoria 2-bis, te lo dico subito: non serve il Responsabile Tecnico.</p></div>
</div></section>
<section class="s white"><div class="wrap narrow">{faq_html(VERDE_FAQ)}</div></section>
{cta_band()}
'''
    return page(path, "Trasporto sfalci e potature conto terzi | Albo Cat. 4 e Responsabile Tecnico",
                "Manutenzione del verde e trasporto di sfalci e potature per conto terzi: quando serve la Categoria 4 con Responsabile Tecnico e quando basta la 2-bis.",
                b, [breadcrumb_schema(items), faq_schema(VERDE_FAQ)])

PRESTANOME_FAQ = [
    ("Posso cambiare RT anche se il mio non ha fatto niente di grave?",
     "Sì, l'impresa può cambiare Responsabile Tecnico quando vuole, con una variazione all'Albo che nomina il nuovo RT. Per i tempi conviene guardare insieme il contratto che hai con il vecchio RT."),
    ("Rischio di restare senza RT durante il cambio?",
     "No, se coordiniamo le date: prima preparo la nomina, poi il vecchio incarico si chiude. Se invece è il tuo RT a lasciare, hai 30 giorni per nominarne uno nuovo."),
    ("Cosa cambia con te?",
     "Ti seguo davvero: controllo mezzi, codici EER e impianti, ti avviso delle scadenze e lascio traccia di tutto nella tua area clienti online. Rispondo su WhatsApp in giornata."),
    ("Devo rifare l'iscrizione?",
     "No. L'iscrizione resta la stessa: cambia solo il nominativo del Responsabile Tecnico."),
]

def prestanome():
    path = "/cambiare-responsabile-tecnico-prestanome/"
    items = [("Home", "/"), ("Cambio Responsabile Tecnico", "/cambio-responsabile-tecnico/"), ("Lasciare un RT prestanome", path)]
    b = page_hero(items, "Il tuo Responsabile Tecnico è solo un nome sulla carta?",
                  "Se il tuo RT non ha mai visto i tuoi mezzi, non ti avvisa delle scadenze e non sai cosa fa, sei scoperto proprio quando serve: in un controllo l'incarico deve risultare effettivo. Cambiarlo è semplice, la pratica la preparo io.",
                  True, "Ciao Octavian, vorrei lasciare il mio RT attuale. La ditta è: ") + f'''
<section class="s"><div class="wrap split">
  <div class="card"><h3>I segnali di un RT prestanome</h3><ul class="x-list mt-1">
    <li>Non risponde, o risponde dopo giorni</li>
    <li>Non ha mai visto i mezzi né controllato i codici EER</li>
    <li>Non ti ha mai avvisato di una scadenza</li>
    <li>Non sai quali impianti ha verificato</li>
    <li>Sul FIR digitale ti ha lasciato da solo</li></ul>
    <p class="mt-1">Un RT che firma e basta non ti protegge: l'incarico deve essere effettivo, con controlli reali.</p></div>
  <div><h2 class="t">Come si cambia</h2>
    <div class="steps">
      <div class="step"><div><h3>Mi scrivi</h3><p>Ragione sociale e categorie: controllo la tua iscrizione.</p></div></div>
      <div class="step"><div><h3>Calcoli il prezzo</h3><p>Online o su WhatsApp, prima di decidere.</p></div></div>
      <div class="step"><div><h3>Preparo la nomina</h3><p>Intercalare RT da firmare e dichiarazione di compatibilità: le preparo io.</p></div></div>
      <div class="step"><div><h3>Facciamo il punto</h3><p>Controllo mezzi, codici EER, scadenze e RENTRI, e ti dico cosa sistemare.</p></div></div>
    </div>
    <div class="cta-row mt-2">{_btn_prezzo()}</div></div>
</div></section>
<section class="s white"><div class="wrap narrow">{faq_html(PRESTANOME_FAQ)}
<p class="mt-2">Vedi anche: <a href="/cambio-responsabile-tecnico/">come funziona il cambio di RT</a> e <a href="/guide/responsabile-tecnico-dimesso-30-giorni/">cosa fare se il tuo RT se ne va</a>.</p></div></section>
{cta_band("Vuoi un RT che ti segue davvero?", "Scrivimi: ti rispondo in giornata, senza impegno.", "Ciao Octavian, vorrei cambiare Responsabile Tecnico. La ditta è: ")}
'''
    return page(path, "Cambiare Responsabile Tecnico prestanome | RT che ti segue davvero",
                "Il tuo RT è solo un nome sulla carta? Come lasciare un Responsabile Tecnico prestanome e nominarne uno che segue davvero mezzi, codici EER e scadenze.",
                b, [breadcrumb_schema(items), faq_schema(PRESTANOME_FAQ)])

# Pagine principali del sito
from layout import *

RT_FAQ = [
    ("Chi è obbligato ad avere un Responsabile Tecnico?",
     "Le imprese iscritte all'Albo Nazionale Gestori Ambientali nelle categorie ordinarie, come la 1, la 4 e la 5: in pratica chi trasporta rifiuti per conto di altri."),
    ("Cosa succede se l'impresa resta senza RT?",
     "La cessazione va comunicata all'Albo entro 30 giorni e il nuovo RT va nominato al massimo entro 90; nel frattempo le funzioni le svolge il legale rappresentante. Se i 90 giorni passano, la Sezione regionale può cancellare le categorie senza RT, e da quel momento non puoi più trasportare quei rifiuti."),
    ("Puoi essere RT di più aziende?",
     "Sì. Per ogni incarico consegno all'impresa la dichiarazione di compatibilità con gli altri incarichi, come richiesto dall'Albo, e accetto solo il numero di clienti che riesco a seguire davvero."),
    ("Cosa è incluso nel canone?",
     "Incarico di RT, gestione del rapporto con l'Albo, attestazioni di idoneità, aggiornamenti normativi, avvisi sulle scadenze, supporto in caso di controlli e risposta in giornata. A parte: prima iscrizione, variazioni all'Albo (nuovo mezzo, codici EER, classe: 250 €), rinnovo, gestione dei FIR, MUD e pratiche straordinarie."),
]

def rt_esterno():
    items = [("Home", "/"), ("Responsabile Tecnico esterno", "/responsabile-tecnico-esterno/")]
    b = page_hero(items, "Responsabile Tecnico esterno per l'Albo Gestori Ambientali",
                  "Sono il Responsabile Tecnico della tua impresa per le categorie 1, 4 e 5. Tu lavori, io tengo in regola iscrizione, mezzi, codici EER e scadenze.") + f'''
<section class="s"><div class="wrap split">
  <div>
    <h2 class="t">Cosa faccio come tuo RT</h2>
    <ul class="check-list">
      <li>Accetto l'incarico e preparo intercalare RT e dichiarazione di compatibilità</li>
      <li>Attesto l'idoneità dei mezzi per i rifiuti che trasporti</li>
      <li>Controllo che i codici EER trasportati siano quelli autorizzati</li>
      <li>Verifico che impianti e destinatari a cui conferisci siano autorizzati</li>
      <li>Preparo rinnovi e variazioni (mezzi, codici, classe), come servizio a parte</li>
      <li>Ti avviso delle scadenze: diritto annuale entro il 30 aprile, rinnovi, MUD</li>
      <li>Ti affianco in caso di controlli di ARPA, Carabinieri Forestali o Polizia Stradale</li>
      <li>Ti spiego le novità normative in parole semplici, con cosa devi fare</li>
    </ul>
  </div>
  <div>
    <div class="card">
      <h3>Per chi è</h3>
      <p>Piccole imprese e ditte individuali di trasporto rifiuti in conto terzi. Alcuni esempi: <a href="/settori/autospurghi/">autospurghi</a>, <a href="/settori/traslochi-sgomberi/">traslochi e sgomberi</a>, <a href="/settori/edilizia-demolizioni-strade/">edilizia e demolizioni</a>.</p>
      <h3 class="mt-2">Quanto costa</h3>
      <p>Dipende da categoria, mezzi e classe. Ti mando un preventivo scritto in giornata, gratis e senza impegno.</p>
      <div class="cta-row mt-2">{btn_call()}<a class="btn btn-ghost" href="/preventivo/">Richiedi il preventivo</a></div>
    </div>
    <div class="note mt-1"><strong>Hai già un RT ma non ti segue come dovrebbe?</strong> Puoi cambiarlo quando vuoi. <a href="/cambio-responsabile-tecnico/">Ecco come funziona il cambio</a>.</div>
  </div>
</div></section>
<section class="s white"><div class="wrap narrow">
  <h2 class="t">Domande frequenti sul Responsabile Tecnico</h2>
  {faq_html(RT_FAQ)}
  <p class="mt-2">Per approfondire: <a href="/guide/responsabile-tecnico-ambientale-cos-e/">chi è il Responsabile Tecnico e perché è obbligatorio</a>.</p>
</div></section>
{cta_band()}
'''
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Responsabile Tecnico esterno Albo Gestori Ambientali",
           "provider": {"@type": "Person", "name": "Octavian Zgardan"}, "areaServed": "IT",
           "offers": {"@type": "Offer", "price": "290", "priceCurrency": "EUR", "description": "Canone mensile Cat. 4, classe F, 1 mezzo"}}
    return page("/responsabile-tecnico-esterno/", "Responsabile Tecnico esterno Albo Gestori Ambientali | Preventivo gratuito",
                "RT esterno per imprese iscritte all'Albo Gestori Ambientali in Cat. 1, 4 e 5: incarico effettivo, avvisi sulle scadenze, supporto nei controlli. Preventivo gratuito, prezzo subito online.",
                b, [breadcrumb_schema(items), faq_schema(RT_FAQ), svc])

FIR_FAQ = [
    ("Posso ancora usare il FIR cartaceo?",
     "No, dal 16 settembre 2026 i soggetti iscritti al RENTRI devono usare il FIR digitale. Il cartaceo è ammesso solo nei casi di malfunzionamento del sistema previsti dalle regole ministeriali."),
    ("Faccio solo trasporto: cosa devo fare sul RENTRI?",
     "L'impresa va iscritta con l'attività corretta (solo trasporto), con le unità locali e le persone abilitate. Poi servono il certificato per la firma e l'app sul telefono degli autisti. Se trasporti per conto di produttori non iscritti, sei spesso tu a dover emettere il formulario."),
    ("Se un FIR ha un errore?",
     "Dipende dalla fase: prima della firma si corregge, dopo serve la procedura di annullamento o rettifica. Scrivimi con il numero del FIR e ti dico come procedere."),
    ("Salvo le registrazioni: basta?",
     "No. Nel registro di carico e scarico sul RENTRI salvare una registrazione non basta: va trasmessa con l'apposito comando. È uno degli errori più frequenti."),
]

def fir():
    items = [("Home", "/"), ("FIR digitale e RENTRI", "/fir-digitale-xfir/")]
    b = page_hero(items, "FIR digitale (xFIR) e RENTRI per trasportatori",
                  "Dal 16 settembre 2026 il formulario è solo digitale. Se ogni FIR ti fa perdere mezz'ora, o non riesci proprio a emetterlo, te lo configuro io. Oppure lo gestisco io per conto tuo, a formulario o con un forfait mensile.",
                  True, "Ciao Octavian, ho un problema con il FIR digitale / RENTRI: ") + f'''
<section class="s"><div class="wrap">
  <div class="grid g2">
    <div class="plan"><h3>Configurazione RENTRI e FIR</h3><div class="for">Una tantum</div><div class="amount"><small>su preventivo</small></div>
      <ul><li>Iscrizione RENTRI o verifica di quella esistente</li><li>Attività corretta (solo trasporto, produzione…)</li><li>Deleghe e persone abilitate</li><li>Certificato di firma RENTRI</li><li>App sul telefono degli autisti</li><li>Primo FIR emesso insieme, dall'inizio alla fine</li></ul>
      {btn_wa("Configuriamolo", "Ciao Octavian, vorrei la configurazione RENTRI e FIR digitale. La ditta è: ", "btn-block")}</div>
    <div class="plan hl"><h3>Gestione FIR per tuo conto</h3><div class="for">Mi mandi i dati, io emetto</div><div class="amount"><small>su preventivo</small></div>
      <ul><li>Emissione, firma e trasmissione del FIR digitale</li><li>Registro di carico e scarico aggiornato e trasmesso</li><li>Controllo codici EER e destinatari autorizzati</li><li>A formulario o forfait mensile</li></ul>
      {btn_wa("Gestiscili tu", "Ciao Octavian, vorrei che gestissi tu i nostri FIR digitali. Ne facciamo circa  al mese.", "btn-block")}</div>
  </div>
</div></section>
<section class="s white"><div class="wrap split">
  <div>
    <h2 class="t">Gli intoppi che risolvo più spesso</h2>
    <ul class="check-list">
      <li>Iscrizione RENTRI fatta con l'attività sbagliata</li>
      <li>Autista o impiegato non abilitato a firmare</li>
      <li>Certificato di firma RENTRI mancante o scaduto</li>
      <li>App non abbinata al telefono (gestione dispositivi mobili)</li>
      <li>Registro salvato ma mai trasmesso</li>
      <li>Produttore non iscritto: chi emette il formulario?</li>
    </ul>
    <p class="mt-2">Guida: <a href="/guide/fir-digitale-problemi-trasportatori/">i problemi più comuni con il FIR digitale</a>.</p>
  </div>
  <div>{faq_html(FIR_FAQ)}</div>
</div></section>
{cta_band("Bloccato con un FIR adesso?", "Mandami per email uno screenshot dell'errore: ti dico cosa fare.", "Ciao Octavian, ho questo errore con il FIR digitale: ")}
'''
    return page("/fir-digitale-xfir/", "FIR digitale (xFIR) e RENTRI per trasportatori | Configurazione e gestione",
                "Dal 16 settembre 2026 il FIR è solo digitale. Configurazione RENTRI per trasportatori, oppure gestione dei FIR per tuo conto. Prezzo su misura in base ai FIR che fai. Risposta in giornata.",
                b, [breadcrumb_schema(items), faq_schema(FIR_FAQ)])

def variazioni():
    items = [("Home", "/"), ("Variazioni Albo", "/variazioni-albo/")]
    faqs = [("Entro quando va comunicato un nuovo mezzo?", "Entro 30 giorni. In caso di urgenza si può chiedere l'utilizzo immediato del mezzo con una procedura dedicata, in attesa del provvedimento."),
            ("Le variazioni sono incluse nel canone RT?", "No: ogni variazione all'Albo (nuovo mezzo, codici EER, classe) è un servizio a parte, 250 € per i miei clienti con canone RT. Gli oneri pubblici dell'Albo restano a carico dell'impresa.")]
    b = page_hero(items, "Variazioni all'Albo: nuovo mezzo, codici EER, classe",
                  "Hai comprato un mezzo, vuoi trasportare un nuovo tipo di rifiuto o stai superando le tonnellate della tua classe? La variazione va fatta prima di trasportare, e per i mezzi entro 30 giorni.") + f'''
<section class="s"><div class="wrap">
  <div class="grid g3">
    <div class="card"><h3>Nuovo mezzo o mezzo dismesso</h3><p>Libretto, eventuale contratto di leasing o noleggio, capacità finanziaria se serve. L'attestazione di idoneità la preparo io.</p></div>
    <div class="card"><h3>Nuovi codici EER</h3><p>Prima di caricare un rifiuto non autorizzato serve la variazione. Ti aiuto a scegliere i codici giusti, anche in vista dei lavori futuri.</p></div>
    <div class="card"><h3>Cambio di classe</h3><p>Se superi le tonnellate della tua classe serve la variazione, con i requisiti della nuova classe.</p></div>
  </div>
  <div class="mt-2">{faq_html(faqs)}</div>
  <p class="mt-2">Guida: <a href="/guide/nuovo-mezzo-variazione-albo/">ho comprato un nuovo mezzo, cosa devo comunicare all'Albo</a>.</p>
</div></section>
{cta_band("Devi fare una variazione?", "Dimmi cosa cambia: ti mando la lista dei documenti e il costo.", "Ciao Octavian, devo fare una variazione all'Albo: ")}
'''
    return page("/variazioni-albo/", "Variazioni Albo Gestori Ambientali: nuovo mezzo, codici EER, classe",
                "Variazione all'Albo Gestori Ambientali per nuovo mezzo, nuovi codici EER o cambio classe, entro i 30 giorni previsti. Per i clienti con canone RT: 250 €.",
                b, [breadcrumb_schema(items), faq_schema(faqs)])

def settore_autospurghi():
    items = [("Home", "/"), ("Settori", "/settori/autospurghi/"), ("Autospurghi", "/settori/autospurghi/")]
    faqs = [("Un autospurgo deve iscriversi all'Albo?", "Sì, se trasporta rifiuti per conto di terzi, come il contenuto di fosse settiche, pozzi neri e fognature di privati e condomini. Di norma serve la Categoria 4, la 5 se tratta anche rifiuti pericolosi."),
            ("Quali codici EER usa un autospurgo?", "I più comuni sono 20 03 04 (fanghi delle fosse settiche) e 20 03 06 (rifiuti della pulizia delle fognature). A seconda dei clienti possono servire altri codici, per esempio fanghi da impianti di trattamento: li scegliamo in base ai lavori che fai davvero."),
            ("Dove scarico?", "Agli impianti di trattamento autorizzati, di solito con una convenzione e una dichiarazione sul rifiuto. Ti aiuto a preparare la documentazione richiesta dall'impianto.")]
    b = page_hero(items, "Responsabile Tecnico per autospurghi",
                  "Fosse settiche, pozzi neri, pulizia fognature per privati e condomini. Ti seguo su iscrizione in Cat. 4, codici EER giusti, convenzioni con gli impianti di scarico e FIR digitale.",
                  True, "Ciao Octavian, ho un autospurgo e mi serve un Responsabile Tecnico. ") + f'''
<section class="s"><div class="wrap split">
  <div>
    <h2 class="t">Cosa seguo per un autospurgo</h2>
    <ul class="check-list">
      <li>Iscrizione in Cat. 4 (o 5) con i codici EER adatti a privati, condomini e aziende</li>
      <li>Attestazione di idoneità per autobotte e cisterna</li>
      <li>Documentazione per la convenzione con l'impianto di scarico</li>
      <li>RENTRI e FIR digitale: chi emette il formulario quando il cliente è un privato</li>
      <li>Variazioni quando aggiungi mezzi o nuovi tipi di intervento</li>
    </ul>
  </div>
  <div class="card"><h3>Esperienza diretta</h3><p>Seguo autospurghi in Emilia-Romagna: iscrizione, aggiunta di codici EER, documentazione per gli impianti di trattamento e passaggio al FIR digitale. Conosco i problemi concreti del settore.</p>
    <h3 class="mt-2">Preventivo</h3><p>Gratis: <a href="/preventivo/">calcola il prezzo online</a> in 2 minuti.</p></div>
</div></section>
<section class="s white"><div class="wrap narrow">{faq_html(faqs)}</div></section>
{cta_band("Hai un autospurgo?", "Scrivimi: ti dico in giornata se la tua iscrizione è a posto.", "Ciao Octavian, ho un autospurgo. Vorrei un check-up della mia iscrizione all'Albo. ")}
'''
    return page("/settori/autospurghi/", "Responsabile Tecnico per autospurghi | Albo Cat. 4, EER 20 03 04 e 20 03 06",
                "RT esterno per autospurghi: iscrizione Albo in Cat. 4, codici EER 20 03 04 e 20 03 06, convenzioni con impianti, FIR digitale per privati e condomini. Preventivo gratuito.",
                b, [breadcrumb_schema(items), faq_schema(faqs)])

def settore_traslochi():
    items = [("Home", "/"), ("Settori", "/settori/traslochi-sgomberi/"), ("Traslochi e sgomberi", "/settori/traslochi-sgomberi/")]
    faqs = [("Faccio traslochi: mi serve l'Albo?", "Se negli sgomberi porti via mobili, materassi, ingombranti o altri rifiuti dei clienti, stai trasportando rifiuti per conto di terzi: serve l'iscrizione in Categoria 4 e un Responsabile Tecnico."),
            ("Quanto costa?", "Dipende da quanti furgoni hai e se sei già iscritto. Ti mando un preventivo scritto in giornata, con gli oneri pubblici indicati a parte.")]
    b = page_hero(items, "Albo Gestori Ambientali per traslochi e sgomberi",
                  "Se durante uno sgombero porti via mobili e ingombranti del cliente, stai trasportando rifiuti per conto terzi. Ti iscrivo in Categoria 4 e divento il tuo RT, con furgoni e codici giusti.",
                  True, "Ciao Octavian, faccio traslochi e sgomberi e mi serve l'iscrizione all'Albo. ") + f'''
<section class="s"><div class="wrap split">
  <div><h2 class="t">Cosa serve</h2><ul class="check-list">
    <li>Iscrizione in Categoria 4, classe F</li><li>Codici EER per ingombranti, legno, metalli e altri rifiuti degli sgomberi</li><li>Attestazione di idoneità dei furgoni</li><li>RENTRI e FIR digitale per ogni trasporto di rifiuti</li></ul></div>
  <div class="card"><h3>Caso reale</h3><p>Una ditta individuale di traslochi in Lombardia con due furgoni è arrivata dal sito: iscrizione in Categoria 4 preparata e incarico di RT avviato, tutto in digitale.</p></div>
</div></section>
<section class="s white"><div class="wrap narrow">{faq_html(faqs)}</div></section>
{cta_band()}
'''
    return page("/settori/traslochi-sgomberi/", "Iscrizione Albo Gestori Ambientali per traslochi e sgomberi | Cat. 4",
                "Traslochi e sgomberi con smaltimento di mobili e ingombranti: serve l'Albo in Categoria 4 con Responsabile Tecnico. Preventivo gratuito in giornata.",
                b, [breadcrumb_schema(items), faq_schema(faqs)])

def chi_sono():
    items = [("Home", "/"), ("Chi sono", "/chi-sono/")]
    b = page_hero(items, "Chi sono", "Octavian Zgardan, Responsabile Tecnico Ambientale iscritto all'Albo Nazionale Gestori Ambientali.", False) + f'''
<section class="s"><div class="wrap about">
  <img src="/assets/octavian-zgardan.jpg" alt="Octavian Zgardan" width="320" height="400">
  <div class="prose">
    <p>Sono iscritto all'Albo Nazionale Gestori Ambientali come <strong>Responsabile Tecnico per le categorie 1, 4 e 5, classe F</strong>, dal 2024. Puoi verificarlo in qualsiasi momento sugli elenchi pubblici dell'Albo.</p>
    <p>Il trasporto lo conosco dall'interno: sono <strong>Transport Manager</strong> in un'azienda di autotrasporto di famiglia a Parma. So cosa significa avere un mezzo fermo, un autista che chiama da un piazzale o una scadenza che arriva nel momento peggiore.</p>
    <p>Ho una laurea in Economia all'Università Cattolica (110 e lode) e lavoro in modo digitale: niente pile di carta, documenti caricati una volta sola, risposte veloci per email.</p>
    <p>Seguo un numero limitato di imprese, e ognuna direttamente: quando scrivi, rispondo io. Per ogni incarico consegno la dichiarazione di compatibilità con gli altri incarichi, come richiesto dall'Albo.</p>
    <div class="pills"><span class="pill">RT Cat. 1, 4, 5 – classe F</span><span class="pill">Iscritto dal 2024</span><span class="pill">Transport Manager</span><span class="pill">Parma · Milano · tutta Italia</span></div>
    <div class="cta-row mt-2">{btn_wa()}{btn_call()}</div>
  </div>
</div></section>
'''
    person = {"@context": "https://schema.org", "@type": "Person", "name": "Octavian Zgardan", "jobTitle": "Responsabile Tecnico Ambientale",
              "image": SITE + "/assets/octavian-zgardan.jpg", "telephone": "+39 347 291 5487", "email": EMAIL, "url": SITE + "/chi-sono/"}
    return page("/chi-sono/", "Octavian Zgardan, Responsabile Tecnico Ambientale | Chi sono",
                "Octavian Zgardan, Responsabile Tecnico Ambientale iscritto all'Albo Gestori Ambientali Cat. 1, 4 e 5 dal 2024, Transport Manager a Parma. Segue personalmente ogni cliente.",
                b, [breadcrumb_schema(items), person])

def contatti():
    items = [("Home", "/"), ("Contatti", "/contatti/")]
    b = page_hero(items, "Contatti e check-up gratuito",
                  "Scrivimi per email: rispondo entro un giorno lavorativo. Se vuoi solo sapere quanto costa, il preventivo online ti dà il prezzo in 2 minuti.", False) + f'''
<section class="s"><div class="wrap split">
  <div class="card">
    <h3>Scrivimi una email</h3>
    <p class="mt-1"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <div class="cta-row mt-1">{btn_mail()}{btn_price("Calcola il prezzo")}</div>
    <p class="mt-1 small muted">Rispondo entro un giorno lavorativo. Puoi allegare foto di documenti ed errori.</p>
  </div>
  <div class="card urgent">
    <span class="badge">Gratis, senza impegno</span>
    <h3>Check-up della tua posizione all'Albo</h3>
    <p>Mi mandi la ragione sociale e controllo:</p>
    <ul class="check-list mt-1">
      <li>Categorie e classe di iscrizione, scadenza del rinnovo</li>
      <li>Mezzi iscritti e codici EER autorizzati</li>
      <li>Responsabile Tecnico in regola con la Delibera 6/2025</li>
      <li>Diritto annuale pagato</li>
      <li>Iscrizione RENTRI e pronti per il FIR digitale</li>
    </ul>
    <p class="mt-1">Ti rispondo entro un giorno lavorativo con cosa è a posto e cosa no.</p>
    <div class="mt-1">{btn_wa("Richiedi il check-up", "Ciao Octavian, vorrei il check-up gratuito della mia posizione all'Albo. Ragione sociale: ", "btn-block")}</div>
  </div>
</div></section>
<section class="s white tight"><div class="wrap center"><p>Vuoi sapere subito quanto costa? <a href="/preventivo/">Calcola il prezzo in 2 minuti</a>.</p></div></section>
'''
    return page("/contatti/", "Contatti e check-up gratuito Albo Gestori Ambientali | Octavian Zgardan",
                "Contatta Octavian Zgardan, Responsabile Tecnico Ambientale: octavian@responsabiletecnicoambientale.it. Check-up gratuito della tua posizione all'Albo e al RENTRI.",
                b, [breadcrumb_schema(items)])

def preventivo():
    if not PREVENTIVO_URL:
        raise SystemExit("PREVENTIVO_URL mancante in _build/layout.py: incolla il link del questionario di RTA Hub")
    items = [("Home", "/"), ("Preventivo", "/preventivo/")]
    passi = [
        ("1", "Rispondi a 5 domande", "Che rifiuti trasporti, quanti mezzi, chi compila i FIR. Niente moduli lunghi."),
        ("2", "Conferma la tua email", "Lasci P.IVA, email e cellulare e ricevi un codice: serve a mostrare il prezzo solo alle imprese vere."),
        ("3", "Vedi subito il prezzo", "Attivazione e canone mensile, tutto compreso. Se ti va bene, ti mando il contratto da firmare online."),
    ]
    righe = "".join(f'<li style="display:flex;gap:12px;margin-top:14px"><span class="badge" style="flex-shrink:0;align-self:flex-start">{n}</span><span><strong>{t}</strong><br><span class="muted">{d}</span></span></li>' for n, t, d in passi)
    b = page_hero(items, "Quanto costa il tuo Responsabile Tecnico? Scoprilo in 2 minuti",
                  "Rispondi a poche domande e vedi subito il prezzo, tutto compreso. Gratis e senza impegno.", False) + f'''
<section class="s"><div class="wrap split">
  <div class="card">
    <h2 style="font-size:1.4rem">Calcola il prezzo adesso</h2>
    <ul style="list-style:none;padding:0;margin:0">{righe}</ul>
    <a class="btn btn-call btn-block mt-2" href="{PREVENTIVO_URL}">Calcola il prezzo →</a>
    <p class="small muted mt-1">Non paghi nulla adesso: prima ricevi il contratto da leggere e firmare. Casi particolari (rifiuti pericolosi, più categorie, tanti mezzi)? Il questionario ti propone una breve chiamata.</p>
    <div class="mt-1">{btn_mail("Preferisco scrivere una email", "Ciao Octavian, vorrei un preventivo per il Responsabile Tecnico. ", "btn-sm")}</div>
  </div>
  <div>
    <div class="card"><h3>Cosa è incluso nel canone</h3><ul class="check-list mt-1">
      <li>Nomina e incarico effettivo di RT</li><li>Attestazioni di idoneità dei mezzi</li><li>Aggiornamenti normativi e avvisi sulle scadenze</li><li>Supporto in caso di controlli</li><li>Risposta entro un giorno lavorativo</li></ul>
      <p class="mt-1 small muted">Preventivo gratuito e senza impegno. Oneri pubblici sempre indicati a parte. Variazioni all'Albo a parte (250 €). Disdetta con 60 giorni di preavviso.</p></div>
    <div class="note mt-1">Ti serve solo il FIR digitale? Vedi <a href="/fir-digitale-xfir/">configurazione RENTRI e gestione FIR</a>.</div>
  </div>
</div></section>
'''
    return page("/preventivo/", "Preventivo Responsabile Tecnico esterno | Prezzo subito, gratuito",
                "Quanto costa un Responsabile Tecnico esterno? Rispondi a 5 domande e vedi subito il prezzo, tutto compreso: iscrizione all'Albo e canone mensile.",
                b, [breadcrumb_schema(items)])

def privacy():
    b = page_hero([("Home", "/"), ("Privacy", "/privacy/")], "Privacy policy", "Ultimo aggiornamento: ottobre 2026", False) + f'''
<section class="s"><div class="wrap narrow prose">
<h2>Titolare del trattamento</h2><p>Octavian Zgardan, Responsabile Tecnico Ambientale — {EMAIL} — tel. {PHONE}.</p>
<h2>Dati raccolti e finalità</h2>
<ul><li><strong>Questionario preventivo</strong> (P.IVA, email, cellulare, dati dell'impresa e risposte al questionario): usati solo per inviarti il preventivo e ricontattarti su tua richiesta. Base giuridica: misure precontrattuali. Il questionario è gestito con RTA Hub, il mio gestionale (fornitori: Vercel per l'hosting, Supabase per il database, Resend per le email).</li>
<li><strong>Messaggi WhatsApp ed email</strong> che mi invii: usati per rispondere alla tua richiesta e, se diventi cliente, per gestire l'incarico.</li>
<li><strong>Dati di navigazione</strong>: dati tecnici registrati dal servizio di hosting (GitHub Pages) per il funzionamento e la sicurezza del sito.</li></ul>
<p>Non invio comunicazioni promozionali senza il tuo consenso e non cedo i dati a terzi per finalità di marketing.</p>
<h2>Cookie e servizi esterni</h2>
<ul><li>Cookie e memoria locale tecnici, necessari al funzionamento (per esempio, ricordare la chiusura dell'avviso cookie).</li>
<li>Google Fonts (Google LLC) per i caratteri tipografici: può comportare il trasferimento dell'indirizzo IP negli USA.</li>
<li>RTA Hub (Vercel, Supabase, Resend), solo per il questionario preventivo e l'area clienti.</li></ul>
<h2>Conservazione</h2><p>Le richieste di preventivo non seguite da un incarico sono conservate per massimo 24 mesi. In caso di incarico, i dati sono conservati per 10 anni per gli obblighi fiscali.</p>
<h2>I tuoi diritti</h2><p>Hai diritto di accesso, rettifica, cancellazione, limitazione, opposizione e portabilità (artt. 15–22 GDPR). Scrivi a {EMAIL}. Puoi proporre reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>
<h2>Trasferimenti extra UE</h2><p>Alcuni fornitori (Google, GitHub, Vercel, Resend) possono trattare dati fuori dall'Unione europea, con le garanzie previste dal GDPR.</p>
</div></section>'''
    return page("/privacy/", "Privacy policy | Octavian Zgardan Responsabile Tecnico Ambientale",
                "Informativa privacy del sito responsabiletecnicoambientale.it.", b)

def area_clienti():
    # The real client area lives on RTA Hub: deadlines, notices, documents, payments (access by email link)
    b = f'''<section class="s"><div class="wrap narrow">
<div class="card" style="max-width:460px;margin:0 auto">
  <h1 style="font-size:1.5rem">Area clienti</h1>
  <p class="muted mt-1">Scadenze, avvisi e documenti della tua azienda, sempre aggiornati. Scrivi l'email della tua azienda e ricevi subito il link di accesso: non serve password.</p>
  <a class="btn btn-call btn-block mt-2" href="{AREA_URL}">Entra nella tua area</a>
</div>
<div class="card mt-2" style="max-width:460px;margin-left:auto;margin-right:auto">
  <h3>Hai una domanda o un problema?</h3>
  <p>Scrivimi per email, anche con foto di documenti o errori. Rispondo entro un giorno lavorativo.</p>
  <div class="cta-row mt-1">{btn_wa()}</div>
</div>
</div></section>'''
    return page("/area-clienti/", "Area clienti | Octavian Zgardan", "Area riservata ai clienti.", b, noindex=True)

def attiva():
    b = f'''<section class="s"><div class="wrap narrow">
<div class="card" style="max-width:560px;margin:0 auto">
  <p style="font-size:2rem;color:var(--green-md)">✓</p>
  <h1 style="font-size:1.6rem">Preventivo accettato</h1>
  <p class="mt-1" id="accetta-subtitle">Grazie! Procedi con il bonifico per attivare il servizio.</p>
  <div class="steps mt-2">
    <div class="step"><div><h3>Effettua il bonifico</h3><p>Importo indicato nel preventivo. Appena lo ricevo, ti mando la fattura e le credenziali dell'area clienti.</p></div></div>
  </div>
  <div class="example mt-1">
    <div class="row"><span>Intestatario</span><span>Zgardan Octavian</span></div>
    <div class="row"><span>IBAN</span><span id="iban" style="font-family:monospace">IT70X0306912748100000008246</span></div>
    <div class="row"><span>Causale</span><span>Servizio RT — <span id="accetta-azienda">la tua azienda</span></span></div>
    <button class="btn btn-ghost btn-sm mt-1" id="btn-copy-iban" onclick="copyIban()">Copia IBAN</button>
  </div>
  <div class="steps mt-2">
    <div class="step"><div><h3>Ricevi le credenziali</h3><p>Entro 24 ore dal bonifico ti arrivano via email.</p></div></div>
    <div class="step"><div><h3>Carica i documenti</h3><p>Nell'area clienti trovi la lista precisa per la tua pratica.</p></div></div>
  </div>
  <p class="mt-2">Domande? {btn_mail()}</p>
</div></div></section>'''
    scripts = '''<script>
(function(){var q=new URLSearchParams(location.search),a=q.get('azienda');if(a){document.getElementById('accetta-azienda').textContent=a;document.getElementById('accetta-subtitle').textContent='Grazie, '+a+'! Procedi con il bonifico per attivare il servizio.'}})();
function copyIban(){navigator.clipboard.writeText('IT70X0306912748100000008246').then(function(){var b=document.getElementById('btn-copy-iban');b.textContent='Copiato ✓';setTimeout(function(){b.textContent='Copia IBAN'},2500)})}
</script>'''
    return page("/attiva/", "Attivazione servizio | Octavian Zgardan", "Attivazione del servizio di Responsabile Tecnico.", b, noindex=True, scripts=scripts)

def not_found():
    b = f'''<section class="s"><div class="wrap narrow center">
<h1 style="font-size:2rem">Pagina non trovata</h1>
<p class="mt-1">Il sito è stato rinnovato e alcune pagine hanno cambiato indirizzo.</p>
<div class="cta-row mt-2" style="justify-content:center"><a class="btn btn-ghost" href="/">Vai alla home</a><a class="btn btn-ghost" href="/guide/">Tutte le guide</a>{btn_wa()}</div>
</div></section>'''
    return page("/404.html", "Pagina non trovata | Responsabile Tecnico Ambientale", "Pagina non trovata.", b, noindex=True)



from nuove import home, iscrizione, cambio_rt, settore_edilizia  # pagine riscritte

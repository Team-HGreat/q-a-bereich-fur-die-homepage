# Fragen & Antworten für die Harbor-Homepage – Einbau

Auftrag an Claude auf dem Rechner mit dem Homepage-Projekt:

1. Texte unten in die Sprachtexte der Homepage übernehmen (gleiche Schlüssel, alle fünf Sprachen).
2. Den Abschnitt `#faq` auf der Startseite direkt nach „Coming Soon“ (`#soon`) und vor dem Spendenblock einbauen, in den Quellen unter `build/`, nicht in der erzeugten Ausgabe.
3. Das CSS an `site.css` anhängen.
4. Im Fuß neben „Wer ist Team HGreat?“ einen Link auf `/#faq` setzen (`/en/#faq` usw.), Beschriftung aus `faqT`.
5. Mit `build/build.py` bauen und zuerst auf dem Testserver zeigen. Live schalten erst nach Freigabe.

## CSS

```css
/* Fragen & Antworten */
.faq{border-top:1px solid var(--line2)}
.faq details{border-bottom:1px solid var(--line2)}
.faq summary{display:flex;align-items:center;justify-content:space-between;gap:20px;min-height:64px;padding:16px 0;cursor:pointer;list-style:none;color:var(--ink);font-size:20px;font-weight:700;line-height:1.35}
.faq summary::-webkit-details-marker{display:none}
.faq summary:hover{color:var(--t2)}
.faq summary svg{flex:none;color:var(--mute);transition:transform .2s}
.faq details[open] summary svg{transform:rotate(180deg);color:var(--o)}
.faq p{margin:0;padding:0 44px 24px 0;max-width:72ch;color:var(--soft)}
.faq p a{text-decoration:underline;text-underline-offset:3px}
.faq code{font:500 .88em "JetBrains Mono",ui-monospace,monospace;color:var(--ink)}
@media(max-width:720px){.faq summary{font-size:18px}.faq p{padding-right:0}}
```

## HTML (deutsche Fassung, die übrigen Sprachen haben denselben Aufbau)

```html
<section class="wrap split" id="faq"><div class="splith"><h2 class="sh" data-i="faqT">Fragen &amp; Antworten</h2><i class="gl"></i><p data-i="faqS">Kurz erklärt, was die meisten wissen wollen.</p></div><div class="splitc"><div class="faq">
<details><summary><span data-i="faq.q1">Was kosten die Apps?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a1">Nichts. Für private, nicht-kommerzielle Nutzung sind alle Harbor-Apps kostenlos und ohne Werbung. Spenden sind freiwillig.</p></details>
<details><summary><span data-i="faq.q2">Auf welchen Geräten laufen sie?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a2">Alle Apps zum Herunterladen laufen auf Windows 10 und 11 (64-bit). Für Linux gibt es alle außer HealthHarbor und SensorHarbor. TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor und DokuHarbor laufen auch per Docker auf einem Server oder NAS. Eine eigene App für macOS oder das Handy gibt es zurzeit nicht.</p></details>
<details><summary><span data-i="faq.q3">Warum warnt Windows beim ersten Start?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a3">Unsere Apps sind (noch) nicht digital signiert, deshalb meldet sich Microsoft Defender SmartScreen. Klicke auf <b>Weitere Informationen</b> und dann auf <b>Trotzdem ausführen</b>. Das ist nur einmal nötig.</p></details>
<details><summary><span data-i="faq.q4">Werden die Downloads auf Viren geprüft?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a4">Ja. Jede Datei wird vor dem Hochladen mit dem Virenscanner ClamAV geprüft. Heruntergeladen wird direkt von <a href="https://github.com/Team-HGreat" rel="noopener">GitHub</a>.</p></details>
<details><summary><span data-i="faq.q5">Was passiert mit meinen Daten?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a5">Die Apps zum Herunterladen arbeiten auf deinem eigenen Gerät oder Server, ohne Tracking. Ins Internet gehen sie nur, wenn eine Funktion es braucht, zum Beispiel für Updates, Webradio, den Mail-Abruf oder eine Online-Suche. Was diese Website speichert, steht im <a href="/datenschutz/">Datenschutz</a>.</p></details>
<details><summary><span data-i="faq.q6">Wie bekomme ich Updates?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a6">Mit dem Windows-Setup und dem Linux-AppImage kommen neue Versionen automatisch. Nur SensorHarbor wartet vor dem Installieren auf deinen Klick. Bei Docker holst du das neue Image mit <code>docker compose pull</code> und startest mit <code>docker compose up -d</code> neu.</p></details>
<details><summary><span data-i="faq.q7">Kann ich die Apps auch am Handy nutzen?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a7">Ja, im Browser: TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor und DokuHarbor laufen per Docker auf deinem Server und sind dann im Heimnetz erreichbar. SensorHarbor zeigt seine Panels auf Wunsch ebenfalls auf Handy und Tablet.</p></details>
<details><summary><span data-i="faq.q8">In welchen Sprachen gibt es die Apps?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a8">Die meisten gibt es auf Deutsch, Englisch, Spanisch, Französisch und Italienisch. DataHarbor, SensorHarbor und CapitalHarbor sind zurzeit nur auf Deutsch.</p></details>
<details><summary><span data-i="faq.q9">Was bedeutet „Beta“?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a9">Die App ist schon nutzbar, wird aber noch erprobt und kann Fehler enthalten. Sichere wichtige Dateien vorher und prüfe wichtige Ergebnisse nach.</p></details>
<details><summary><span data-i="faq.q10">Wie komme ich zu CapitalHarbor?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a10">CapitalHarbor ist nur für Mitglieder, und ein Konto gibt es nur mit Einladung. Eine <a href="/login/">Mitgliedschaft kannst du hier anfragen</a>. Gehandelt wird nur mit Spielgeld, und die App ist keine Anlageberatung.</p></details>
<details><summary><span data-i="faq.q11">Fehler gefunden oder eine Idee?</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></summary><p data-i="faq.a11">Schreib uns an <a href="mailto:team.hgreat@icloud.com">team.hgreat@icloud.com</a>. Am besten mit App, Version und einer kurzen Beschreibung, was passiert ist.</p></details>
</div></div></section>
```

## Texte

```json
{
 "de": {
  "faqT": "Fragen &amp; Antworten",
  "faqS": "Kurz erklärt, was die meisten wissen wollen.",
  "faq.q1": "Was kosten die Apps?",
  "faq.a1": "Nichts. Für private, nicht-kommerzielle Nutzung sind alle Harbor-Apps kostenlos und ohne Werbung. Spenden sind freiwillig.",
  "faq.q2": "Auf welchen Geräten laufen sie?",
  "faq.a2": "Alle Apps zum Herunterladen laufen auf Windows 10 und 11 (64-bit). Für Linux gibt es alle außer HealthHarbor und SensorHarbor. TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor und DokuHarbor laufen auch per Docker auf einem Server oder NAS. Eine eigene App für macOS oder das Handy gibt es zurzeit nicht.",
  "faq.q3": "Warum warnt Windows beim ersten Start?",
  "faq.a3": "Unsere Apps sind (noch) nicht digital signiert, deshalb meldet sich Microsoft Defender SmartScreen. Klicke auf <b>Weitere Informationen</b> und dann auf <b>Trotzdem ausführen</b>. Das ist nur einmal nötig.",
  "faq.q4": "Werden die Downloads auf Viren geprüft?",
  "faq.a4": "Ja. Jede Datei wird vor dem Hochladen mit dem Virenscanner ClamAV geprüft. Heruntergeladen wird direkt von <a href=\"https://github.com/Team-HGreat\" rel=\"noopener\">GitHub</a>.",
  "faq.q5": "Was passiert mit meinen Daten?",
  "faq.a5": "Die Apps zum Herunterladen arbeiten auf deinem eigenen Gerät oder Server, ohne Tracking. Ins Internet gehen sie nur, wenn eine Funktion es braucht, zum Beispiel für Updates, Webradio, den Mail-Abruf oder eine Online-Suche. Was diese Website speichert, steht im <a href=\"/datenschutz/\">Datenschutz</a>.",
  "faq.q6": "Wie bekomme ich Updates?",
  "faq.a6": "Mit dem Windows-Setup und dem Linux-AppImage kommen neue Versionen automatisch. Nur SensorHarbor wartet vor dem Installieren auf deinen Klick. Bei Docker holst du das neue Image mit <code>docker compose pull</code> und startest mit <code>docker compose up -d</code> neu.",
  "faq.q7": "Kann ich die Apps auch am Handy nutzen?",
  "faq.a7": "Ja, im Browser: TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor und DokuHarbor laufen per Docker auf deinem Server und sind dann im Heimnetz erreichbar. SensorHarbor zeigt seine Panels auf Wunsch ebenfalls auf Handy und Tablet.",
  "faq.q8": "In welchen Sprachen gibt es die Apps?",
  "faq.a8": "Die meisten gibt es auf Deutsch, Englisch, Spanisch, Französisch und Italienisch. DataHarbor, SensorHarbor und CapitalHarbor sind zurzeit nur auf Deutsch.",
  "faq.q9": "Was bedeutet „Beta“?",
  "faq.a9": "Die App ist schon nutzbar, wird aber noch erprobt und kann Fehler enthalten. Sichere wichtige Dateien vorher und prüfe wichtige Ergebnisse nach.",
  "faq.q10": "Wie komme ich zu CapitalHarbor?",
  "faq.a10": "CapitalHarbor ist nur für Mitglieder, und ein Konto gibt es nur mit Einladung. Eine <a href=\"/login/\">Mitgliedschaft kannst du hier anfragen</a>. Gehandelt wird nur mit Spielgeld, und die App ist keine Anlageberatung.",
  "faq.q11": "Fehler gefunden oder eine Idee?",
  "faq.a11": "Schreib uns an <a href=\"mailto:team.hgreat@icloud.com\">team.hgreat@icloud.com</a>. Am besten mit App, Version und einer kurzen Beschreibung, was passiert ist."
 },
 "en": {
  "faqT": "Questions &amp; answers",
  "faqS": "Quick answers to what most people want to know.",
  "faq.q1": "What do the apps cost?",
  "faq.a1": "Nothing. All Harbor apps are free for private, non-commercial use and contain no ads. Donations are voluntary.",
  "faq.q2": "Which devices do they run on?",
  "faq.a2": "All downloadable apps run on Windows 10 and 11 (64-bit). All except HealthHarbor and SensorHarbor are available for Linux. TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor and DokuHarbor also run on a server or NAS with Docker. There is currently no separate app for macOS or phones.",
  "faq.q3": "Why does Windows show a warning on first start?",
  "faq.a3": "Our apps are not digitally signed (yet), so Microsoft Defender SmartScreen steps in. Click <b>More info</b>, then <b>Run anyway</b>. You only need to do this once.",
  "faq.q4": "Are the downloads checked for viruses?",
  "faq.a4": "Yes. Every file is checked with the ClamAV scanner before it is uploaded. You download directly from <a href=\"https://github.com/Team-HGreat\" rel=\"noopener\">GitHub</a>.",
  "faq.q5": "What happens to my data?",
  "faq.a5": "The downloadable apps work on your own device or server, without tracking. They only go online when a feature needs it, for example for updates, web radio, fetching e-mails or an online search. The <a href=\"/en/datenschutz/\">privacy policy</a> explains what this website stores.",
  "faq.q6": "How do I get updates?",
  "faq.a6": "With the Windows setup and the Linux AppImage, new versions arrive automatically. Only SensorHarbor waits for your click before installing. With Docker, fetch the new image with <code>docker compose pull</code> and restart with <code>docker compose up -d</code>.",
  "faq.q7": "Can I use the apps on my phone?",
  "faq.a7": "Yes, in the browser: TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor and DokuHarbor run on your server with Docker and can then be reached in your home network. SensorHarbor can also show its panels on phones and tablets.",
  "faq.q8": "Which languages are available?",
  "faq.a8": "Most apps are available in German, English, Spanish, French and Italian. DataHarbor, SensorHarbor and CapitalHarbor are currently in German only.",
  "faq.q9": "What does “Beta” mean?",
  "faq.a9": "The app is ready to use but still being tested, and may contain bugs. Back up important files first and double-check important results.",
  "faq.q10": "How do I get access to CapitalHarbor?",
  "faq.a10": "CapitalHarbor is for members only, and accounts are by invitation. You can <a href=\"/login/\">request membership here</a>. Trading uses play money only, and the app is not investment advice.",
  "faq.q11": "Found a bug or have an idea?",
  "faq.a11": "Write to us at <a href=\"mailto:team.hgreat@icloud.com\">team.hgreat@icloud.com</a>. Ideally, include the app, the version and a short description of what happened."
 },
 "es": {
  "faqT": "Preguntas y respuestas",
  "faqS": "Respuestas breves a lo que casi todos quieren saber.",
  "faq.q1": "¿Cuánto cuestan las apps?",
  "faq.a1": "Nada. Todas las apps Harbor son gratis para uso privado y no comercial, y no tienen publicidad. Las donaciones son voluntarias.",
  "faq.q2": "¿En qué dispositivos funcionan?",
  "faq.a2": "Todas las apps descargables funcionan en Windows 10 y 11 (64 bits). Para Linux están todas menos HealthHarbor y SensorHarbor. TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor y DokuHarbor también funcionan con Docker en un servidor o NAS. Por ahora no hay una app propia para macOS ni para el móvil.",
  "faq.q3": "¿Por qué avisa Windows la primera vez?",
  "faq.a3": "Nuestras apps (aún) no están firmadas digitalmente, por eso aparece Microsoft Defender SmartScreen. Haz clic en <b>Más información</b> y luego en <b>Ejecutar de todas formas</b>. Solo hace falta una vez.",
  "faq.q4": "¿Se analizan las descargas en busca de virus?",
  "faq.a4": "Sí. Cada archivo se analiza con el antivirus ClamAV antes de subirlo. La descarga se hace directamente desde <a href=\"https://github.com/Team-HGreat\" rel=\"noopener\">GitHub</a>.",
  "faq.q5": "¿Qué pasa con mis datos?",
  "faq.a5": "Las apps descargables trabajan en tu propio dispositivo o servidor, sin rastreo. Solo se conectan a internet cuando una función lo necesita, por ejemplo para actualizaciones, radio web, leer el correo o una búsqueda en línea. Lo que guarda esta web se explica en la <a href=\"/es/datenschutz/\">política de privacidad</a>.",
  "faq.q6": "¿Cómo recibo las actualizaciones?",
  "faq.a6": "Con el instalador de Windows y la AppImage de Linux, las nuevas versiones llegan automáticamente. Solo SensorHarbor espera tu clic antes de instalar. Con Docker, descarga la nueva imagen con <code>docker compose pull</code> y reinicia con <code>docker compose up -d</code>.",
  "faq.q7": "¿Puedo usar las apps en el móvil?",
  "faq.a7": "Sí, en el navegador: TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor y DokuHarbor funcionan con Docker en tu servidor y quedan accesibles en tu red doméstica. SensorHarbor también puede mostrar sus paneles en el móvil y la tableta.",
  "faq.q8": "¿En qué idiomas están las apps?",
  "faq.a8": "La mayoría está en alemán, inglés, español, francés e italiano. DataHarbor, SensorHarbor y CapitalHarbor están por ahora solo en alemán.",
  "faq.q9": "¿Qué significa «Beta»?",
  "faq.a9": "La app ya se puede usar, pero sigue en pruebas y puede contener errores. Haz antes una copia de los archivos importantes y comprueba los resultados importantes.",
  "faq.q10": "¿Cómo accedo a CapitalHarbor?",
  "faq.a10": "CapitalHarbor es solo para miembros y las cuentas se crean por invitación. Puedes <a href=\"/login/\">solicitar acceso aquí</a>. Solo se opera con dinero ficticio y la app no es asesoramiento financiero.",
  "faq.q11": "¿Has encontrado un error o tienes una idea?",
  "faq.a11": "Escríbenos a <a href=\"mailto:team.hgreat@icloud.com\">team.hgreat@icloud.com</a>. Si puedes, indica la app, la versión y una breve descripción de lo ocurrido."
 },
 "fr": {
  "faqT": "Questions et réponses",
  "faqS": "L’essentiel de ce que tout le monde veut savoir.",
  "faq.q1": "Combien coûtent les applis ?",
  "faq.a1": "Rien. Toutes les applis Harbor sont gratuites pour un usage privé et non commercial, et sans publicité. Les dons sont facultatifs.",
  "faq.q2": "Sur quels appareils fonctionnent-elles ?",
  "faq.a2": "Toutes les applis à télécharger fonctionnent sous Windows 10 et 11 (64 bits). Toutes sauf HealthHarbor et SensorHarbor existent pour Linux. TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor et DokuHarbor tournent aussi avec Docker sur un serveur ou un NAS. Il n’y a pas encore d’appli dédiée pour macOS ou pour téléphone.",
  "faq.q3": "Pourquoi Windows affiche-t-il un avertissement au premier lancement ?",
  "faq.a3": "Nos applis ne sont pas (encore) signées numériquement, d’où le message de Microsoft Defender SmartScreen. Clique sur <b>Informations complémentaires</b> puis sur <b>Exécuter quand même</b>. Une seule fois suffit.",
  "faq.q4": "Les téléchargements sont-ils contrôlés ?",
  "faq.a4": "Oui. Chaque fichier est analysé avec l’antivirus ClamAV avant d’être mis en ligne. Le téléchargement se fait directement depuis <a href=\"https://github.com/Team-HGreat\" rel=\"noopener\">GitHub</a>.",
  "faq.q5": "Que deviennent mes données ?",
  "faq.a5": "Les applis à télécharger travaillent sur ton propre appareil ou serveur, sans pistage. Elles ne vont sur Internet que si une fonction en a besoin, par exemple pour les mises à jour, la radio web, la lecture des e-mails ou une recherche en ligne. La <a href=\"/fr/datenschutz/\">politique de confidentialité</a> explique ce que ce site enregistre.",
  "faq.q6": "Comment recevoir les mises à jour ?",
  "faq.a6": "Avec l’installateur Windows et l’AppImage Linux, les nouvelles versions arrivent automatiquement. Seul SensorHarbor attend ton clic avant d’installer. Avec Docker, récupère la nouvelle image avec <code>docker compose pull</code>, puis relance avec <code>docker compose up -d</code>.",
  "faq.q7": "Puis-je utiliser les applis sur mon téléphone ?",
  "faq.a7": "Oui, dans le navigateur : TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor et DokuHarbor tournent avec Docker sur ton serveur et sont alors accessibles sur ton réseau domestique. SensorHarbor peut aussi afficher ses panneaux sur téléphone et tablette.",
  "faq.q8": "Dans quelles langues les applis existent-elles ?",
  "faq.a8": "La plupart existent en allemand, anglais, espagnol, français et italien. DataHarbor, SensorHarbor et CapitalHarbor sont pour l’instant uniquement en allemand.",
  "faq.q9": "Que veut dire « Bêta » ?",
  "faq.a9": "L’appli est déjà utilisable, mais encore en test, et peut contenir des erreurs. Sauvegarde d’abord tes fichiers importants et vérifie les résultats importants.",
  "faq.q10": "Comment accéder à CapitalHarbor ?",
  "faq.a10": "CapitalHarbor est réservé aux membres, et les comptes se créent uniquement sur invitation. Tu peux <a href=\"/login/\">demander un accès ici</a>. On n’y utilise que de l’argent fictif, et l’appli n’est pas un conseil en investissement.",
  "faq.q11": "Un bug ou une idée ?",
  "faq.a11": "Écris-nous à <a href=\"mailto:team.hgreat@icloud.com\">team.hgreat@icloud.com</a>. Indique si possible l’appli, la version et une courte description du problème."
 },
 "it": {
  "faqT": "Domande e risposte",
  "faqS": "In breve, quello che quasi tutti vogliono sapere.",
  "faq.q1": "Quanto costano le app?",
  "faq.a1": "Niente. Tutte le app Harbor sono gratuite per uso privato e non commerciale, e senza pubblicità. Le donazioni sono facoltative.",
  "faq.q2": "Su quali dispositivi funzionano?",
  "faq.a2": "Tutte le app da scaricare funzionano su Windows 10 e 11 (64 bit). Per Linux ci sono tutte tranne HealthHarbor e SensorHarbor. TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor e DokuHarbor funzionano anche con Docker su un server o NAS. Al momento non c’è un’app dedicata per macOS o per il telefono.",
  "faq.q3": "Perché Windows mostra un avviso al primo avvio?",
  "faq.a3": "Le nostre app non sono (ancora) firmate digitalmente, perciò interviene Microsoft Defender SmartScreen. Fai clic su <b>Ulteriori informazioni</b> e poi su <b>Esegui comunque</b>. Serve una sola volta.",
  "faq.q4": "I download vengono controllati contro i virus?",
  "faq.a4": "Sì. Ogni file viene controllato con l’antivirus ClamAV prima del caricamento. Il download avviene direttamente da <a href=\"https://github.com/Team-HGreat\" rel=\"noopener\">GitHub</a>.",
  "faq.q5": "Che cosa succede ai miei dati?",
  "faq.a5": "Le app da scaricare lavorano sul tuo dispositivo o server, senza tracciamento. Vanno su Internet solo quando una funzione lo richiede, per esempio per aggiornamenti, radio web, lettura della posta o una ricerca online. Che cosa salva questo sito è spiegato nell’<a href=\"/it/datenschutz/\">informativa sulla privacy</a>.",
  "faq.q6": "Come ricevo gli aggiornamenti?",
  "faq.a6": "Con il setup di Windows e l’AppImage di Linux le nuove versioni arrivano automaticamente. Solo SensorHarbor aspetta il tuo clic prima di installare. Con Docker scarichi la nuova immagine con <code>docker compose pull</code> e riavvii con <code>docker compose up -d</code>.",
  "faq.q7": "Posso usare le app sul telefono?",
  "faq.a7": "Sì, nel browser: TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor e DokuHarbor funzionano con Docker sul tuo server e sono poi raggiungibili nella rete di casa. Anche SensorHarbor può mostrare i suoi pannelli su telefono e tablet.",
  "faq.q8": "In quali lingue sono disponibili le app?",
  "faq.a8": "La maggior parte è in tedesco, inglese, spagnolo, francese e italiano. DataHarbor, SensorHarbor e CapitalHarbor sono per ora solo in tedesco.",
  "faq.q9": "Che cosa significa «Beta»?",
  "faq.a9": "L’app è già utilizzabile, ma è ancora in prova e può contenere errori. Fai prima un backup dei file importanti e ricontrolla i risultati importanti.",
  "faq.q10": "Come accedo a CapitalHarbor?",
  "faq.a10": "CapitalHarbor è solo per membri e gli account si creano solo su invito. Puoi <a href=\"/login/\">richiedere l’accesso qui</a>. Si opera solo con denaro fittizio e l’app non è una consulenza finanziaria.",
  "faq.q11": "Hai trovato un errore o hai un’idea?",
  "faq.a11": "Scrivici a <a href=\"mailto:team.hgreat@icloud.com\">team.hgreat@icloud.com</a>. Se possibile, indica l’app, la versione e una breve descrizione di che cosa è successo."
 }
}
```

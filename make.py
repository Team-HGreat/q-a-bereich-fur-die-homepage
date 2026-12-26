# Erzeugt faq-*.html, faq-texte.json, faq.css und faq-einbau.md. Texte hier ändern, dann: python3 make.py
import json,os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'')
M='<a href="mailto:team.hgreat@icloud.com">team.hgreat@icloud.com</a>'
L='<a href="/login/">'
D='TuneHarbor, RiffHarbor, ShellHarbor, DataHarbor'
T={
'de':('Fragen & Antworten','Kurz erklärt, was die meisten wissen wollen.',[
('Was kosten die Apps?','Nichts. Für private, nicht-kommerzielle Nutzung sind alle Harbor-Apps kostenlos und ohne Werbung. Spenden sind freiwillig.'),
('Auf welchen Geräten laufen sie?',f'Alle Apps zum Herunterladen laufen auf Windows 10 und 11 (64-bit). Für Linux gibt es alle außer HealthHarbor und SensorHarbor. {D} und DokuHarbor laufen auch per Docker auf einem Server oder NAS. Eine eigene App für macOS oder das Handy gibt es zurzeit nicht.'),
('Warum warnt Windows beim ersten Start?','Unsere Apps sind (noch) nicht digital signiert, deshalb meldet sich Microsoft Defender SmartScreen. Klicke auf <b>Weitere Informationen</b> und dann auf <b>Trotzdem ausführen</b>. Das ist nur einmal nötig.'),
('Werden die Downloads auf Viren geprüft?','Ja. Jede Datei wird vor dem Hochladen mit dem Virenscanner ClamAV geprüft. Heruntergeladen wird direkt von <a href="https://github.com/Team-HGreat" rel="noopener">GitHub</a>.'),
('Was passiert mit meinen Daten?','Die Apps zum Herunterladen arbeiten auf deinem eigenen Gerät oder Server, ohne Tracking. Ins Internet gehen sie nur, wenn eine Funktion es braucht, zum Beispiel für Updates, Webradio, den Mail-Abruf oder eine Online-Suche. Was diese Website speichert, steht im <a href="{p}/datenschutz/">Datenschutz</a>.'),
('Wie bekomme ich Updates?','Mit dem Windows-Setup und dem Linux-AppImage kommen neue Versionen automatisch. Nur SensorHarbor wartet vor dem Installieren auf deinen Klick. Bei Docker holst du das neue Image mit <code>docker compose pull</code> und startest mit <code>docker compose up -d</code> neu.'),
('Kann ich die Apps auch am Handy nutzen?',f'Ja, im Browser: {D} und DokuHarbor laufen per Docker auf deinem Server und sind dann im Heimnetz erreichbar. SensorHarbor zeigt seine Panels auf Wunsch ebenfalls auf Handy und Tablet.'),
('In welchen Sprachen gibt es die Apps?','Die meisten gibt es auf Deutsch, Englisch, Spanisch, Französisch und Italienisch. DataHarbor, SensorHarbor und CapitalHarbor sind zurzeit nur auf Deutsch.'),
('Was bedeutet „Beta“?','Die App ist schon nutzbar, wird aber noch erprobt und kann Fehler enthalten. Sichere wichtige Dateien vorher und prüfe wichtige Ergebnisse nach.'),
('Wie komme ich zu CapitalHarbor?',f'CapitalHarbor ist nur für Mitglieder, und ein Konto gibt es nur mit Einladung. Eine <a href="/login/">Mitgliedschaft kannst du hier anfragen</a>. Gehandelt wird nur mit Spielgeld, und die App ist keine Anlageberatung.'),
('Fehler gefunden oder eine Idee?',f'Schreib uns an {M}. Am besten mit App, Version und einer kurzen Beschreibung, was passiert ist.'),
]),
'en':('Questions & answers','Quick answers to what most people want to know.',[
('What do the apps cost?','Nothing. All Harbor apps are free for private, non-commercial use and contain no ads. Donations are voluntary.'),
('Which devices do they run on?',f'All downloadable apps run on Windows 10 and 11 (64-bit). All except HealthHarbor and SensorHarbor are available for Linux. {D} and DokuHarbor also run on a server or NAS with Docker. There is currently no separate app for macOS or phones.'),
('Why does Windows show a warning on first start?','Our apps are not digitally signed (yet), so Microsoft Defender SmartScreen steps in. Click <b>More info</b>, then <b>Run anyway</b>. You only need to do this once.'),
('Are the downloads checked for viruses?','Yes. Every file is checked with the ClamAV scanner before it is uploaded. You download directly from <a href="https://github.com/Team-HGreat" rel="noopener">GitHub</a>.'),
('What happens to my data?','The downloadable apps work on your own device or server, without tracking. They only go online when a feature needs it, for example for updates, web radio, fetching e-mails or an online search. The <a href="{p}/datenschutz/">privacy policy</a> explains what this website stores.'),
('How do I get updates?','With the Windows setup and the Linux AppImage, new versions arrive automatically. Only SensorHarbor waits for your click before installing. With Docker, fetch the new image with <code>docker compose pull</code> and restart with <code>docker compose up -d</code>.'),
('Can I use the apps on my phone?',f'Yes, in the browser: {D} and DokuHarbor run on your server with Docker and can then be reached in your home network. SensorHarbor can also show its panels on phones and tablets.'),
('Which languages are available?','Most apps are available in German, English, Spanish, French and Italian. DataHarbor, SensorHarbor and CapitalHarbor are currently in German only.'),
('What does “Beta” mean?','The app is ready to use but still being tested, and may contain bugs. Back up important files first and double-check important results.'),
('How do I get access to CapitalHarbor?','CapitalHarbor is for members only, and accounts are by invitation. You can <a href="/login/">request membership here</a>. Trading uses play money only, and the app is not investment advice.'),
('Found a bug or have an idea?',f'Write to us at {M}. Ideally, include the app, the version and a short description of what happened.'),
]),
'es':('Preguntas y respuestas','Respuestas breves a lo que casi todos quieren saber.',[
('¿Cuánto cuestan las apps?','Nada. Todas las apps Harbor son gratis para uso privado y no comercial, y no tienen publicidad. Las donaciones son voluntarias.'),
('¿En qué dispositivos funcionan?',f'Todas las apps descargables funcionan en Windows 10 y 11 (64 bits). Para Linux están todas menos HealthHarbor y SensorHarbor. {D} y DokuHarbor también funcionan con Docker en un servidor o NAS. Por ahora no hay una app propia para macOS ni para el móvil.'),
('¿Por qué avisa Windows la primera vez?','Nuestras apps (aún) no están firmadas digitalmente, por eso aparece Microsoft Defender SmartScreen. Haz clic en <b>Más información</b> y luego en <b>Ejecutar de todas formas</b>. Solo hace falta una vez.'),
('¿Se analizan las descargas en busca de virus?','Sí. Cada archivo se analiza con el antivirus ClamAV antes de subirlo. La descarga se hace directamente desde <a href="https://github.com/Team-HGreat" rel="noopener">GitHub</a>.'),
('¿Qué pasa con mis datos?','Las apps descargables trabajan en tu propio dispositivo o servidor, sin rastreo. Solo se conectan a internet cuando una función lo necesita, por ejemplo para actualizaciones, radio web, leer el correo o una búsqueda en línea. Lo que guarda esta web se explica en la <a href="{p}/datenschutz/">política de privacidad</a>.'),
('¿Cómo recibo las actualizaciones?','Con el instalador de Windows y la AppImage de Linux, las nuevas versiones llegan automáticamente. Solo SensorHarbor espera tu clic antes de instalar. Con Docker, descarga la nueva imagen con <code>docker compose pull</code> y reinicia con <code>docker compose up -d</code>.'),
('¿Puedo usar las apps en el móvil?',f'Sí, en el navegador: {D} y DokuHarbor funcionan con Docker en tu servidor y quedan accesibles en tu red doméstica. SensorHarbor también puede mostrar sus paneles en el móvil y la tableta.'),
('¿En qué idiomas están las apps?','La mayoría está en alemán, inglés, español, francés e italiano. DataHarbor, SensorHarbor y CapitalHarbor están por ahora solo en alemán.'),
('¿Qué significa «Beta»?','La app ya se puede usar, pero sigue en pruebas y puede contener errores. Haz antes una copia de los archivos importantes y comprueba los resultados importantes.'),
('¿Cómo accedo a CapitalHarbor?','CapitalHarbor es solo para miembros y las cuentas se crean por invitación. Puedes <a href="/login/">solicitar acceso aquí</a>. Solo se opera con dinero ficticio y la app no es asesoramiento financiero.'),
('¿Has encontrado un error o tienes una idea?',f'Escríbenos a {M}. Si puedes, indica la app, la versión y una breve descripción de lo ocurrido.'),
]),
'fr':('Questions et réponses','L’essentiel de ce que tout le monde veut savoir.',[
('Combien coûtent les applis ?','Rien. Toutes les applis Harbor sont gratuites pour un usage privé et non commercial, et sans publicité. Les dons sont facultatifs.'),
('Sur quels appareils fonctionnent-elles ?',f'Toutes les applis à télécharger fonctionnent sous Windows 10 et 11 (64 bits). Toutes sauf HealthHarbor et SensorHarbor existent pour Linux. {D} et DokuHarbor tournent aussi avec Docker sur un serveur ou un NAS. Il n’y a pas encore d’appli dédiée pour macOS ou pour téléphone.'),
('Pourquoi Windows affiche-t-il un avertissement au premier lancement ?','Nos applis ne sont pas (encore) signées numériquement, d’où le message de Microsoft Defender SmartScreen. Clique sur <b>Informations complémentaires</b> puis sur <b>Exécuter quand même</b>. Une seule fois suffit.'),
('Les téléchargements sont-ils contrôlés ?','Oui. Chaque fichier est analysé avec l’antivirus ClamAV avant d’être mis en ligne. Le téléchargement se fait directement depuis <a href="https://github.com/Team-HGreat" rel="noopener">GitHub</a>.'),
('Que deviennent mes données ?','Les applis à télécharger travaillent sur ton propre appareil ou serveur, sans pistage. Elles ne vont sur Internet que si une fonction en a besoin, par exemple pour les mises à jour, la radio web, la lecture des e-mails ou une recherche en ligne. La <a href="{p}/datenschutz/">politique de confidentialité</a> explique ce que ce site enregistre.'),
('Comment recevoir les mises à jour ?','Avec l’installateur Windows et l’AppImage Linux, les nouvelles versions arrivent automatiquement. Seul SensorHarbor attend ton clic avant d’installer. Avec Docker, récupère la nouvelle image avec <code>docker compose pull</code>, puis relance avec <code>docker compose up -d</code>.'),
('Puis-je utiliser les applis sur mon téléphone ?',f'Oui, dans le navigateur : {D} et DokuHarbor tournent avec Docker sur ton serveur et sont alors accessibles sur ton réseau domestique. SensorHarbor peut aussi afficher ses panneaux sur téléphone et tablette.'),
('Dans quelles langues les applis existent-elles ?','La plupart existent en allemand, anglais, espagnol, français et italien. DataHarbor, SensorHarbor et CapitalHarbor sont pour l’instant uniquement en allemand.'),
('Que veut dire « Bêta » ?','L’appli est déjà utilisable, mais encore en test, et peut contenir des erreurs. Sauvegarde d’abord tes fichiers importants et vérifie les résultats importants.'),
('Comment accéder à CapitalHarbor ?','CapitalHarbor est réservé aux membres, et les comptes se créent uniquement sur invitation. Tu peux <a href="/login/">demander un accès ici</a>. On n’y utilise que de l’argent fictif, et l’appli n’est pas un conseil en investissement.'),
('Un bug ou une idée ?',f'Écris-nous à {M}. Indique si possible l’appli, la version et une courte description du problème.'),
]),
'it':('Domande e risposte','In breve, quello che quasi tutti vogliono sapere.',[
('Quanto costano le app?','Niente. Tutte le app Harbor sono gratuite per uso privato e non commerciale, e senza pubblicità. Le donazioni sono facoltative.'),
('Su quali dispositivi funzionano?',f'Tutte le app da scaricare funzionano su Windows 10 e 11 (64 bit). Per Linux ci sono tutte tranne HealthHarbor e SensorHarbor. {D} e DokuHarbor funzionano anche con Docker su un server o NAS. Al momento non c’è un’app dedicata per macOS o per il telefono.'),
('Perché Windows mostra un avviso al primo avvio?','Le nostre app non sono (ancora) firmate digitalmente, perciò interviene Microsoft Defender SmartScreen. Fai clic su <b>Ulteriori informazioni</b> e poi su <b>Esegui comunque</b>. Serve una sola volta.'),
('I download vengono controllati contro i virus?','Sì. Ogni file viene controllato con l’antivirus ClamAV prima del caricamento. Il download avviene direttamente da <a href="https://github.com/Team-HGreat" rel="noopener">GitHub</a>.'),
('Che cosa succede ai miei dati?','Le app da scaricare lavorano sul tuo dispositivo o server, senza tracciamento. Vanno su Internet solo quando una funzione lo richiede, per esempio per aggiornamenti, radio web, lettura della posta o una ricerca online. Che cosa salva questo sito è spiegato nell’<a href="{p}/datenschutz/">informativa sulla privacy</a>.'),
('Come ricevo gli aggiornamenti?','Con il setup di Windows e l’AppImage di Linux le nuove versioni arrivano automaticamente. Solo SensorHarbor aspetta il tuo clic prima di installare. Con Docker scarichi la nuova immagine con <code>docker compose pull</code> e riavvii con <code>docker compose up -d</code>.'),
('Posso usare le app sul telefono?',f'Sì, nel browser: {D} e DokuHarbor funzionano con Docker sul tuo server e sono poi raggiungibili nella rete di casa. Anche SensorHarbor può mostrare i suoi pannelli su telefono e tablet.'),
('In quali lingue sono disponibili le app?','La maggior parte è in tedesco, inglese, spagnolo, francese e italiano. DataHarbor, SensorHarbor e CapitalHarbor sono per ora solo in tedesco.'),
('Che cosa significa «Beta»?','L’app è già utilizzabile, ma è ancora in prova e può contenere errori. Fai prima un backup dei file importanti e ricontrolla i risultati importanti.'),
('Come accedo a CapitalHarbor?','CapitalHarbor è solo per membri e gli account si creano solo su invito. Puoi <a href="/login/">richiedere l’accesso qui</a>. Si opera solo con denaro fittizio e l’app non è una consulenza finanziaria.'),
('Hai trovato un errore o hai un’idea?',f'Scrivici a {M}. Se possibile, indica l’app, la versione e una breve descrizione di che cosa è successo.'),
]),
}
CSS='''/* Fragen & Antworten */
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
'''
SVG='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg>'
def esc(s): return s.replace(' & ',' &amp; ')
texts={}; html={}
for l,(t,s,qa) in T.items():
  assert len(qa)==11
  p='' if l=='de' else '/'+l
  d={'faqT':esc(t),'faqS':s}
  for i,(q,a) in enumerate(qa,1): d[f'faq.q{i}']=q; d[f'faq.a{i}']=a.replace('{p}',p)
  texts[l]=d
  html[l]=f'<section class="wrap split" id="faq"><div class="splith"><h2 class="sh" data-i="faqT">{d["faqT"]}</h2><i class="gl"></i><p data-i="faqS">{s}</p></div><div class="splitc"><div class="faq">\n'+'\n'.join(f'<details><summary><span data-i="faq.q{i}">{d[f"faq.q{i}"]}</span>{SVG}</summary><p data-i="faq.a{i}">{d[f"faq.a{i}"]}</p></details>' for i in range(1,12))+'\n</div></div></section>\n'
  open(f'{OUT}faq-{l}.html','w').write(html[l])
json.dump(texts,open(OUT+'faq-texte.json','w'),ensure_ascii=False,indent=1); open(OUT+'faq.css','w').write(CSS)
md=f'''# Fragen & Antworten für die Harbor-Homepage – Einbau

Auftrag an Claude auf dem Rechner mit dem Homepage-Projekt:

1. Texte unten in die Sprachtexte der Homepage übernehmen (gleiche Schlüssel, alle fünf Sprachen).
2. Den Abschnitt `#faq` auf der Startseite direkt nach „Coming Soon“ (`#soon`) und vor dem Spendenblock einbauen, in den Quellen unter `build/`, nicht in der erzeugten Ausgabe.
3. Das CSS an `site.css` anhängen.
4. Im Fuß neben „Wer ist Team HGreat?“ einen Link auf `/#faq` setzen (`/en/#faq` usw.), Beschriftung aus `faqT`.
5. Mit `build/build.py` bauen und zuerst auf dem Testserver zeigen. Live schalten erst nach Freigabe.

## CSS

```css
{CSS}```

## HTML (deutsche Fassung, die übrigen Sprachen haben denselben Aufbau)

```html
{html["de"]}```

## Texte

```json
{json.dumps(texts,ensure_ascii=False,indent=1)}
```
'''
open(OUT+'faq-einbau.md','w').write(md)

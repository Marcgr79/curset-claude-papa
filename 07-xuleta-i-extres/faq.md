---
titol: Preguntes freqüents
descripcio: Dubtes habituals, què fer quan Claude s'equivoca, i privacitat.
---

# Preguntes freqüents

## 1. Què fer quan Claude s'equivoca

### Claude m'ha donat una dada que no és certa. Com pot ser?
Claude escriu molt bé i amb molta seguretat, fins i tot quan s'equivoca. Pot **inventar-se** una xifra, una font o un nom (en diem *al·lucinació*). No ho fa expressament: és una limitació d'aquestes eines. La regla d'or: **Claude prepara, tu verifiques.** Sobretot preus, xifres, normativa (REACH, CLP), noms de persones i dates.

### Què faig quan veig un error?
No comencis de nou. Digues-li directament què està malament:

:::prompt
Això no és correcte: [el que està malament]. La dada bona és [dada correcta]. Corregeix-ho i revisa si hi ha altres errors semblants a la resposta.
:::

### No sé si una dada és correcta. Com ho comprovo?
1. Pregunta-li d'on ho ha tret: *"D'on ho has tret? Dona'm la font exacta."*
2. Obre l'enllaç i comprova que la font diu realment això.
3. Si és un càlcul, demana-li: *"Torna a fer el càlcul des de zero, pas a pas."*
4. Si és una dada del teu Excel, mira la cel·la original.
5. Si no hi ha font fiable, **no la facis servir** davant d'un client.

### Ha fet malament un càlcul de marge. Me'n puc refiar per a números?
Per a càlculs, és molt més fiable quan **treballa amb el fitxer Excel adjunt** (llavors fa el càlcul de debò) que quan "calcula de cap" al xat. Bones pràctiques:
- Adjunta l'Excel en comptes d'enganxar números solts.
- Demana-li que t'ensenyi el càlcul pas a pas.
- Comprova 2 o 3 resultats a mà o a l'Excel.

### M'ha entès malament el que li demanava.
Gairebé sempre és perquè li faltava context. Afegeix-ne: per a qui és, per a què, quina llargada, quin to. O demana-li que pregunti abans: *"Abans de començar, fes-me les preguntes que necessitis."*

### La resposta és massa llarga / massa formal / massa "de màquina".
Normal a la primera. Digues-li: *"més curt"*, *"com si ho escrigués jo, més directe"*, *"treu les frases fetes"*. Millor encara: al teu Projecte, a les instruccions, enganxa-hi 2 o 3 mails teus reals (anonimitzats) i escriu *"escriu com jo"*.

### Em diu que no pot fer una cosa que abans sí que feia.
Pot passar si: no té activada la cerca web, el fitxer és massa gran, has arribat al límit d'ús del pla, o la funció no està disponible a la teva app. Prova: obrir una conversa nova, revisar que la funció (cerca, fitxers) estigui activada, o esperar si t'avisa del límit.

### La conversa s'ha fet molt llarga i comença a fer coses rares.
Les converses molt llargues el poden confondre. Demana-li un resum (*"Resumeix el que hem decidit fins ara"*), copia'l i comença una **conversa nova** enganxant-hi el resum.

## 2. Privacitat i dades de l'empresa

:::compte
Fas servir un **compte personal** de Claude, no un compte de l'empresa. Això vol dir que la teva empresa no l'ha aprovat ni controlat. **Consulta la política d'IA de la teva empresa** abans de posar-hi qualsevol informació de feina. En cas de dubte, anonimitza.
:::

### Què NO hauria d'enganxar mai a Claude?
Fes servir el **semàfor** de M3: 🟢 endavant · 🟡 només anonimitzat · 🔴 mai. Són vermells:

- Preus reals de clients concrets, condicions de contractes, descomptes pactats.
- Contractes, ofertes confidencials o documents marcats com a interns/confidencials.
- Dades personals: telèfons, mails, DNI, dades de salut de persones.
- Fórmules, processos o informació tècnica secreta de l'empresa.
- Informació estratègica: plans de preus de l'any vinent, resultats no publicats, llistes de clients amb volums.
- Contrasenyes o accessos de cap mena.

### Llavors, com l'aprofito per a la feina?
**Anonimitzant**:
- Clients → "Client A", "Distribuïdor Nord".
- Preus → índexs (base 100) o preus inventats amb la mateixa proporció.
- Persones → càrrecs ("el director de compres").
- Producte secret → família genèrica ("resina epoxi").

Claude t'ajuda igual de bé amb dades anonimitzades: l'estructura del mail, el càlcul, l'argumentació són els mateixos.

### Puc fer servir Claude al portàtil de la feina?
El teu portàtil és **de l'empresa** i el compte de Claude és **personal**. Això vol dir dues coses: l'empresa té l'última paraula sobre què s'hi instal·la, i el que fas en aquell ordinador pot estar **monitorat**. Abans d'instal·lar res, **pregunta a IT**. Aquestes són les preguntes:

1. "Tenim una política sobre l'ús d'eines d'IA com Claude? On la puc llegir?"
2. "Puc instal·lar l'app d'escriptori de Claude en aquest portàtil?" (i, si vas per Cowork, Claude in Chrome o Claude Code: "Cal permís d'administrador o activar la virtualització?")
3. "Puc fer servir el meu compte personal de Claude per a feina, amb dades anonimitzades?"
4. "L'empresa té o pot donar comptes de Claude d'empresa (Team o Enterprise)?"

**Per què et convé demanar un compte d'empresa?** Perquè llavors l'empresa el controla i l'aprova: podries treballar amb dades reals segons la seva política, i connectar el correu i el calendari de feina amb el seu permís.

**Mentre IT no et respongui, tens alternatives:**
- **claude.ai al navegador** del portàtil: no cal instal·lar res.
- **L'app del mòbil**, el teu mòbil personal.
- El **portàtil de casa** per a Cowork o Claude Code, amb el material fictici del curs.

:::compte
Al portàtil de l'empresa: **no connectis el correu, el calendari ni el Drive corporatius** al teu compte personal, i **no donis a Cowork carpetes de xarxa ni de OneDrive de l'empresa**. Fes les pràctiques amb el material fictici del curs o amb còpies anonimitzades.
:::

### Anthropic fa servir les meves converses per entrenar Claude?
En els comptes personals (Free, Pro, Max) hi ha una opció a **Configuració → Privacitat** que es diu **"Ajuda a millorar Claude"** (en anglès, *Help improve Claude*). Si està **activada**, les teves converses es poden fer servir per millorar els models; si està **desactivada**, no. **Recomanació: desactiva-la.** [CAPTURA: pantalla Configuració → Privacitat amb l'interruptor]

### Quant de temps guarden les meves converses?
Segons la documentació actual d'Anthropic: si **no** permets l'ús per entrenar, les converses que esborres desapareixen dels sistemes en uns **30 dies**; si el permets, fins a **5 anys**. Les converses que esborres no s'utilitzen per entrenar. (Les condicions poden canviar: revisa privacy.claude.com.)

### Hi ha alguna manera de fer una conversa "que no quedi"?
Sí: el **xat d'incògnit**. No es guarda al teu historial i no es fa servir per entrenar, encara que tinguis activada l'opció de millorar Claude. Útil per a consultes puntuals delicades (però la regla d'anonimitzar continua valent).

### Algú d'Anthropic llegeix les meves converses?
No de manera habitual. Només en casos concrets, per exemple si un sistema automàtic detecta un possible ús indegut o si tu envies valoracions (el botó del polze amunt/avall). Més detalls a la pàgina de privacitat d'Anthropic.

### I els connectors (correu, calendari, Drive)? És segur?
Quan connectes el correu o el Drive, Claude pot llegir el que hi hagi quan li demanis una tasca. Amb el teu compte personal, **connecta només comptes personals**. El correu, el calendari i el Drive **de l'empresa no** s'hi connecten, tret que IT t'ho autoritzi per escrit o l'empresa et doni un compte de Claude d'empresa. Les pràctiques del curs amb connectors les pots fer amb el teu Gmail personal o amb material fictici.

### I Cowork, que toca fitxers del meu portàtil?
Cowork només treballa amb les carpetes que tu li dones. Bones pràctiques: crea una carpeta específica (p.ex. `Claude-feina`) **només amb material fictici del curs o còpies anonimitzades**. Mai li donis carpetes de xarxa, de OneDrive de l'empresa ni tot el disc. Revisa el que et proposa abans de dir-li que esborri o mogui fitxers. Al portàtil de l'empresa, és possible que IT hagi de donar permís per activar Cowork.

## 3. Dubtes pràctics

### Haig d'escriure en català? Puc demanar-li coses en anglès?
Escriu en l'idioma en què pensis més ràpid (català, perfecte) i digues-li en quin idioma vols el resultat: *"Escriu-lo en anglès."*

### Quina diferència hi ha entre el xat normal i un Projecte?
Al xat normal, Claude no sap res de tu (excepte el que recordi la memòria). Dins el **Projecte "La meva feina"**, ja sap qui ets, què vens i com escrius. Per a feina, treballa sempre dins el Projecte.

### Pro o Max? Què necessito?
Per començar, **Pro**. Si veus que arribes sovint al límit (sobretot fent servir Cowork o Claude Code), es pot passar a Max. Ho veiem a M1.

### Funciona sense internet? A l'avió?
No. Claude necessita connexió. A l'avió amb wifi, sí.

### El mòbil i el portàtil comparteixen les converses?
Sí. Amb el mateix compte, veus les mateixes converses i Projectes al mòbil, a l'app d'escriptori i a la web.

### Puc fer servir Claude per a temes personals?
És clar: viatges, receptes, dubtes mèdics generals (sempre consultant el metge), aprendre coses. Com més el facis servir, més ràpid n'aprendràs.

### Què passa si m'equivoco jo? Puc "trencar" alguna cosa?
Al xat, no: el pitjor que passa és una resposta dolenta. Amb **Cowork** i **Claude Code**, que poden modificar fitxers, treballa sempre amb còpies i llegeix el que et proposa abans d'aprovar-ho.

### On trobo ajuda si em quedo encallat?
1. Pregunta-li al mateix Claude: *"Com es fa [X] a Claude?"* (i comprova-ho).
2. El centre d'ajuda oficial: support.claude.com.
3. Aquest curs: glossari i biblioteca de prompts.

---
modul: M13
leccio: L02
titol: El brief del dilluns
durada_min: 18
nivell: intermedi
objectius:
  - Crear una tasca setmanal que prepari la setmana cada dilluns a primera hora
  - Fer-ho sense connectar el correu ni el calendari de l'empresa
  - Saber quan i com es podria ampliar amb connectors (només amb el vistiplau d'IT)
material: []
---

# El brief del dilluns

:::perque
Els dilluns comencen amb 80 mails, 4 visites i la sensació de no saber per on agafar la setmana. Imagina obrir el mòbil a les 7:30 i tenir el context de la setmana resumit en mitja pàgina: festius als països dels clients, fires, notícies que has de saber abans de trucar a ningú. El muntes una vegada i et funciona tot l'any.
:::

:::compte
**Fas servir el teu compte personal de Claude en un portàtil de l'empresa.** Per això el brief **no llegeix el correu ni el calendari corporatius**: connectar-los a un compte personal pot anar contra la política de l'empresa (ho vas veure al M3). La versió principal d'aquesta lliçó funciona sense connectors i corre al núvol, encara que tinguis el portàtil apagat.
:::

## La versió principal: sense correu (10 minuts)

1. **Scheduled > New task > Create with Claude** (a l'app o a **claude.ai** al navegador).
2. Enganxa:

:::prompt
Cada dilluns a les 7:00 (hora de Madrid) prepara'm un "Brief de la setmana" en català, màxim mitja pàgina, per a un comercial de productes químics que treballa amb clients a Espanya, Portugal, França, Alemanya i Escandinàvia:

1. DATES CLAU: festius d'aquesta setmana a Espanya (i per comunitats autònomes), Portugal, França, Alemanya i Dinamarca, on els clients no hi seran. Fires, congressos o esdeveniments del sector químic, pintures, plàstics o tractament d'aigües d'aquesta setmana o la següent.
2. CONTEXT: 3 titulars de la setmana passada que un comercial de químiques hauria de conèixer abans de parlar amb clients (amb enllaç a la font).
3. UNA PREGUNTA PER FER: una pregunta interessant per obrir conversa amb un client industrial aquesta setmana, lligada a l'actualitat.
4. RECORDATORIS FIXOS: "Revisa la llista de seguiments (dimecres)", "Actualitza el CRM abans de divendres", "Prepara amb la skill visita-client les visites dels propers 3 dies".

Fes servir la cerca web i cita les fonts. No inventis dates: si no estàs segur d'un festiu, marca'l amb [VERIFICAR].
:::

3. Respon les preguntes de Claude (fus horari, idioma...).
4. Revisa el resum: freqüència **setmanal, dilluns, 7:00**. Clica **Schedule**.
5. Executa-la ara a mà per veure com queda (encara que no sigui dilluns).

[CAPTURA: resultat del "Brief de la setmana" amb les quatre seccions]

## I la meva agenda? (3 minuts cada dilluns)

El brief no veu la teva agenda, però la pots afegir en 1 minut, **sense copiar res de l'Outlook de l'empresa**. Obre el resultat del brief al mòbil i, a sota, dicta o escriu:

:::prompt
Aquesta setmana: dilluns oficina, dimarts visita a un client de pintures a València, dimecres viatge a Lió, dijous reunió interna, divendres oficina. Amb això i el brief, digues-me en 5 línies què hauria de preparar cada dia i quines visites he de preparar amb la skill visita-client.
:::

:::consell
Fixa't que diem "un client de pintures a València", no el nom del client, ni el de la persona, ni res de l'agenda real. Per organitzar-te, a Claude li n'hi ha prou amb això. Els detalls del client els dones després, anonimitzats, quan preparis la visita.
:::

:::consell
L'última frase del prompt, **"No inventis dates: si no estàs segur, marca-ho"**, és una xarxa de seguretat. En una tasca que corre sola, sempre deixa clar què ha de fer quan no està segur.
:::

## Ampliació: amb correu i calendari, només si IT ho autoritza

Si algun dia **IT t'autoritza per escrit** a connectar el correu i el calendari de feina, o l'empresa et dona un **compte de Claude d'empresa** (Team o Enterprise), el brief pot llegir-los. Fins aleshores, **no ho facis**. Per si arriba el moment:

1. Comprova a **Settings > Connectors** (o **Customize > Connectors**) que tens el correu i el calendari connectats (M11).
2. Afegeix al prompt de la tasca:

:::prompt
A més: 1) AGENDA: les meves reunions i viatges d'aquesta setmana segons el calendari, per dies. 2) MAILS PENDENTS: mails dels últims 7 dies que em demanen resposta i no he contestat (qui, de què va, urgència). 3) TOP 3 de la setmana. No enviïs cap mail ni modifiquis el calendari: només llegeix i resumeix.
:::

:::compte
Si un connector està configurat com a **"Always ask"** (demanar permís sempre), la tasca es pot quedar aturada esperant que diguis que sí, o acabar sense fer-lo servir. Revisa els permisos dels connectors que farà servir la tasca.
:::

:::exercici
1. Crea la tasca **"Brief del dilluns"** amb la versió principal i executa-la a mà.
2. Comprova un dels festius o una de les fires amb l'enllaç de la font.
3. Fes-li **una millora** editant les instruccions (a la L04 veuràs com). Idees: "afegeix el temps a Lió i a València", "màxim 12 línies", "afegeix el canvi EUR/USD".
4. Practica el pas "I la meva agenda?" amb una setmana inventada, sense noms de clients.
5. Dilluns vinent, comprova al mòbil que t'ha arribat el brief.
:::

## Mini-test

:::quiz
P: Fas servir el compte personal de Claude al portàtil de l'empresa. Pots connectar-hi el correu corporatiu perquè el brief el llegeixi?
- [ ] Sí, és més pràctic
- [x] Només si IT ho autoritza explícitament o si l'empresa et dona un compte de Claude d'empresa
- [ ] Sí, si després esborro el xat
Explicació: Connectar el correu de feina a un compte personal pot anar contra la política de l'empresa. Sense permís d'IT, fes servir la versió sense correu.
:::

:::quiz
P: Vols que Claude tingui en compte la teva agenda de la setmana. Què li dones?
- [ ] Una captura de l'Outlook amb totes les reunions
- [x] Un resum genèric: "dimarts visita a un client de pintures a València"
- [ ] El nom i el telèfon de tots els clients que veuràs
Explicació: Per organitzar-te, n'hi ha prou amb un resum sense dades identificables. Els detalls, anonimitzats, quan preparis cada visita.
:::

:::quiz
P: Per què el prompt diu "No inventis dates: si no estàs segur, marca-ho"?
- [ ] Perquè si no, la tasca no s'executa
- [x] Perquè la tasca corre sola i val més que marqui el dubte que no pas que s'inventi un festiu
- [ ] No serveix de res
Explicació: Quan Claude treballa sense que tu miris, donar-li permís per dir "no n'estic segur" redueix els errors.
:::

## Victòria

A partir de dilluns, la setmana et ve **preparada**, sense tocar cap dada de l'empresa. 15 minuts de feina avui = 20 minuts estalviats cada dilluns de l'any.

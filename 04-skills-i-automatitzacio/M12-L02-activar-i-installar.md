---
modul: M12
leccio: L02
titol: Activar les skills i instal·lar-ne una
durada_min: 15
nivell: intermedi
objectius:
  - Activar l'opció que fa funcionar les skills
  - Instal·lar una skill des d'un fitxer .zip a l'app de Windows
  - Comprovar que Claude la fa servir
material: [05-material-practica/skills-llestes/visita-client.zip]
---

# Activar les skills i instal·lar-ne una

:::perque
En 15 minuts tindràs la primera rutina comercial instal·lada. A partir d'avui, preparar una visita et costarà una frase en lloc d'un prompt de mitja pàgina.
:::

:::compte
**Portàtil de l'empresa.** Pujar una skill no instal·la res al Windows: queda guardada al teu compte de Claude. Per tant, no necessites IT per a aquesta lliçó. Si no tens l'app d'escriptori (perquè IT no l'ha autoritzat), fes exactament els mateixos passos a **claude.ai** al navegador.
:::

## Pas 1 — Activa l'opció necessària (2 minuts)

Les skills funcionen dins l'"ordinador intern" de Claude, el mateix que fa servir per crear Excels i presentacions. Per això cal tenir activada aquesta opció:

1. Obre l'**app de Claude** al portàtil (o **claude.ai** al navegador).
2. Clica el teu nom o la teva inicial (a baix a l'esquerra) i després **Settings** (Configuració).
3. Ves a **Capabilities** (Capacitats).
4. Comprova que l'interruptor **Code execution and file creation** està activat. En algunes versions es diu **Create and edit files**.

[CAPTURA: Settings > Capabilities amb l'interruptor "Code execution and file creation" activat]

:::consell
Si al M7 ja vas demanar a Claude que et creés un Excel, probablement ja ho tens activat. Comprova-ho igualment: és 10 segons.
:::

## Pas 2 — Troba on viuen les skills (1 minut)

A la barra lateral esquerra de l'app, busca **Customize** (Personalitzar) i dins, **Skills**. Hi veuràs una llista amb les skills que ja tens, cadascuna amb un interruptor per activar-la o desactivar-la.

[CAPTURA: Customize > Skills amb la llista de skills i els interruptors]

:::compte
L'app de Claude canvia sovint de disseny. Si a la barra lateral no veus **Customize** però sí **Plugins**, les skills són allà dins. Les passes són gairebé iguals: busca el botó **Add** (Afegir). Si et perds, pregunta-li a Claude mateix: "On són les skills a la meva app de Claude per a Windows?"
:::

## Pas 3 — Instal·la la skill "visita-client" (5 minuts)

A la carpeta del curs tens 4 skills llestes, en fitxers `.zip`. **No els descomprimeixis**: Claude els vol tal com estan.

1. Ves a **Customize > Skills**.
2. Clica el botó **+** (o **Add**).
3. Tria **Upload a skill** (Pujar una skill). Si et surt primer **+ Create skill**, clica'l i dins tria **Upload a skill**.
4. Selecciona el fitxer `05-material-practica/skills-llestes/visita-client.zip`.
5. Si apareix un botó **Upload**, clica'l.
6. La skill apareixerà a la llista. Comprova que l'**interruptor està activat**.

[CAPTURA: diàleg "Upload a skill" amb el fitxer visita-client.zip seleccionat]

Si tens la versió amb **Plugins**: **Plugins > Add > Upload plugin** i el mateix fitxer. Sortirà a **Your plugins**.

:::compte
Instal·la només skills que vinguin d'algú de confiança (com aquestes del curs, o les que facis tu). Una skill són instruccions que Claude seguirà: una skill d'origen desconegut podria demanar-li coses que no vols.
:::

## Pas 4 — Prova-la (5 minuts)

Obre una **conversa nova** (millor dins del Projecte "La meva feina") i escriu:

:::prompt
Dijous vaig a veure l'Ana Ruiz, cap de Compres de Polimers Iberia SL (Catalunya). Ens compren sobretot Vallacryl E-45 i Valltex DOTP. Les seves vendes han baixat el 2026 i està molesta per la pujada de preus de l'1 de gener de 2027 (+7,5% Vallacryl, +8% DOTP). Prepara'm la visita.
:::

Fixa't en dues coses:

- Mentre treballa, Claude sol mostrar que està **llegint la skill** (veuràs el nom "visita-client" en el seu procés). [CAPTURA: indicador de Claude llegint la skill visita-client]
- El resultat té **sempre la mateixa estructura**: la que diu la skill, no una d'improvisada.

Si vols forçar-la, digues-li directament: "Fes servir la skill visita-client".

:::exercici
1. Activa **Code execution and file creation** (Pas 1).
2. Instal·la `visita-client.zip` (Pas 3) i comprova que l'interruptor està activat.
3. Fes el prompt del Pas 4 en una conversa nova.
4. Ara prova-ho amb un altre client, sense explicar-li l'estructura: "La setmana que ve visito Lars Thygesen de Nordhavn Plastics, a Dinamarca. Hem tingut retards i un problema de qualitat amb el DOTP i hem de renovar el contracte. Prepara'm la visita."
5. Compara les dues fitxes: tenen els mateixos apartats? Aquesta és la gràcia d'una skill.
:::

## Si alguna cosa no va

| Problema | Solució |
|---|---|
| No trobes **Customize** ni **Plugins** | Actualitza l'app (menú de l'app > Check for updates) i torna-la a obrir. |
| Error en pujar el `.zip` | No l'has de descomprimir ni canviar-li el nom. Torna a agafar el fitxer original. |
| Claude no fa servir la skill | Comprova que l'interruptor està activat i que has obert una **conversa nova**. Ho veurem amb més detall a la L05. |

## Mini-test

:::quiz
P: Quina opció de Settings cal tenir activada perquè les skills funcionin?
- [ ] Memory
- [x] Code execution and file creation (o "Create and edit files")
- [ ] Web search
Explicació: Les skills s'executen amb l'eina interna de Claude per treballar amb fitxers i codi. Sense aquesta opció, no funcionen.
:::

:::quiz
P: Tens el fitxer visita-client.zip. Què en fas?
- [ ] El descomprimeixo i pujo els fitxers un per un
- [x] El pujo tal com està a Customize > Skills > Upload a skill
- [ ] L'enganxo a la conversa cada vegada
Explicació: Claude espera el .zip sencer. Un cop pujat, queda instal·lat al teu compte i no cal tornar-lo a adjuntar.
:::

:::quiz
P: Algú et passa per WhatsApp una skill "per fer ofertes increïbles" d'origen desconegut. Què fas?
- [ ] La instal·lo, total és un fitxer de text
- [x] No la instal·lo sense saber qui l'ha fet i què diu
- [ ] La instal·lo només al mòbil
Explicació: Una skill conté instruccions que Claude seguirà. Només n'instal·lis de fonts de confiança.
:::

## Victòria

Tens la primera skill instal·lada i has vist com Claude prepara una visita completa amb una sola frase.

---
modul: M07
leccio: L05
titol: Crear Excels nous i Claude dins d'Excel
durada_min: 15
nivell: intermedi
objectius:
  - Encarregar un Excel nou amb fórmules, formats i validacions
  - Conèixer el complement Claude per a Excel i quan té sentit
  - Saber què és Claude Sheets
material: []
---

# Crear Excels nous i Claude dins d'Excel

:::perque
Fins ara has portat Excels a Claude. Ara li demanaràs que te'n **construeixi** un de nou: una calculadora d'ofertes que fas servir cada setmana, amb les fórmules ben fetes i protegida contra errors. I veuràs que també hi ha una manera de tenir Claude dins el mateix Excel.
:::

## Pas 1 — Encarrega un Excel com a un becari

Descriu què vols que faci, no com fer-ho:

:::prompt
Crea'm un Excel per calcular ofertes de preu a clients. Ha de tenir:

Pestanya "Oferta":
- Camps d'entrada (en groc): client, producte (llista desplegable amb: Vallacryl E-45, Vallpox L-200, Valltex DOTP, Aquaval PAC-18, Vallfoam S-10), quantitat en kg, Incoterm (llista: EXW, FCA, DAP, DDP), descompte en %.
- El preu de tarifa i el cost per kg s'han de buscar automàticament a la pestanya "Preus".
- Si l'Incoterm és DAP o DDP, afegeix el cost de transport per kg de la pestanya "Preus".
- Resultats: preu final €/kg, import total, marge €/kg i marge sobre venda en %.
- Si el marge és inferior al 15%, que la cel·la es posi vermella i surti el missatge "Cal aprovació del director".

Pestanya "Preus": una taula amb els 5 productes, preu de tarifa, cost i cost de transport en €/kg. De moment inventa valors realistes; després hi posaré els meus.

Fes servir fórmules reals d'Excel (no valors calculats) i protegeix les cel·les que no són d'entrada. Que funcioni amb l'Excel en castellà o català a Windows.
:::

Descarrega'l i prova-lo: canvia el producte, posa un descompte del 10%, canvia l'Incoterm a DAP. Es posa vermell quan toca? `[CAPTURA: Excel d'ofertes amb la cel·la de marge en vermell i el missatge d'aprovació]`

:::consell
Si alguna cosa falla, no la corregeixis tu: torna a la conversa i explica-ho com a un becari. "Quan poso DAP no suma el transport" o "la llista desplegable no surt". Claude et tornarà una versió corregida.
:::

## Pas 2 — Claude dins d'Excel (complement)

Hi ha una altra manera de treballar: el complement **Claude per a Excel** (*Claude for Excel*), que obre un panell de Claude al costat del teu full. Llegeix el llibre obert, et respon amb referència a les cel·les concretes, corregeix errors com `#REF!` i pot modificar el full mantenint les fórmules.

Què has de saber:

- **Plans**: disponible amb plans de pagament (Pro, Max i superiors). No amb el pla gratuït.
- **Windows**: funciona amb Excel de **Microsoft 365** a Windows (també a Mac i a Excel per al web). **No** funciona amb Excel 2016 o 2019 de llicència fixa, ni a l'iPad o Android.
- **Com s'instal·la**: des de la botiga de complements de Microsoft (AppSource), cercant "Claude for Microsoft 365", botó **Get it now** (Obtenir-lo ara). Després, a Excel: **Inici → Complements**, tries Claude i hi entres amb el teu compte de Claude `[CAPTURA: panell de Claude obert a la dreta d'un full d'Excel]`.
- Els complements de Claude per a Excel, PowerPoint, Word i Outlook **comparteixen context**: el que fas en un, el pots continuar en un altre.

:::compte
**Portàtil de l'empresa = Excel de l'empresa.** Al portàtil de la feina, instal·lar complements sovint està bloquejat o necessita permís d'informàtica, i connectar-hi el teu compte **personal** de Claude per treballar Excels de l'empresa pot anar contra la política de dades (M3). Pregunta-ho a informàtica. Si hi ha problemes, practica-ho amb el teu Excel personal (o Excel per al web amb el teu compte de Microsoft personal) i amb els fitxers de pràctica.
:::

Quan és millor cada opció?

- **Pujar l'Excel a la conversa**: per a preguntes, anàlisis, gràfics i per generar Excels nous. Funciona a tot arreu, fins i tot al mòbil.
- **Complement dins d'Excel**: quan estàs treballant en un full gran i complex i vols que Claude hi faci canvis allà mateix, cel·la per cel·la.

## Pas 3 — Claude Sheets (per saber que existeix)

Claude també té un full de càlcul propi, **Claude Sheets** (en fase beta als plans de pagament), que obres dins de Claude: tu i Claude editeu les mateixes cel·les, amb fórmules, gràfics i desplegables, i el pots exportar a .xlsx o compartir amb un enllaç. És útil per a coses ràpides i per compartir, però per a la teva feina diària amb Excels de l'empresa, el més pràctic continua sent l'Excel de sempre. En parlarem més al M10 (artifacts).

:::exercici
**La teva calculadora d'ofertes** (10 minuts)

1. Demana l'Excel del pas 1. Després, puja-li també `llista-preus-costos-2026.xlsx` i demana: "Omple la pestanya Preus amb les dades d'aquest Excel per a aquests 5 productes".
2. Descarrega'l i prova 3 casos: sense descompte, amb un 10% i amb DDP.
3. Troba alguna cosa que no t'agradi o no funcioni i demana la correcció a la conversa.
4. Pregunta a informàtica (o mira-ho tu, si és el teu ordinador) si pots instal·lar el complement Claude per a Excel. Apunta la resposta: la necessitaràs al M11.
:::

## Mini-test

:::quiz
P: Com és millor demanar a Claude un Excel nou?
- [ ] Dient-li exactament quines fórmules ha de posar a cada cel·la
- [x] Explicant què ha de fer l'Excel i què ha de passar en cada cas, com a un becari
- [ ] Pujant un Excel buit
Explicació: Claude sap escriure les fórmules. El que necessita és saber què vols aconseguir: camps d'entrada, càlculs, alertes.
:::

:::quiz
P: Tens Excel 2019 de llicència fixa a l'ordinador. Pots fer servir el complement Claude per a Excel?
- [ ] Sí, funciona amb qualsevol Excel
- [x] No, necessita Excel de Microsoft 365 (o Excel per al web)
- [ ] Només si tens el pla Max
Explicació: El complement no funciona amb Excel 2016 o 2019 de llicència fixa. Necessites Microsoft 365, la versió web o Mac recent.
:::

:::quiz
P: Vols instal·lar el complement de Claude a l'Excel del portàtil de la feina. Què fas primer?
- [x] Preguntar a informàtica si està permès, perquè el teu compte de Claude és personal
- [ ] Instal·lar-lo, que és gratuït
- [ ] Fer servir el compte de Claude d'un company
Explicació: Els portàtils corporatius tenen polítiques sobre complements i dades. El teu Claude és personal: millor tenir el vistiplau abans.
:::

## Victòria

Tens una calculadora d'ofertes feta a mida, amb alertes de marge, que hauries trigat un dia a muntar. I saps quines eines existeixen per treballar amb Claude dins d'Excel. Mòdul d'Excels acabat!

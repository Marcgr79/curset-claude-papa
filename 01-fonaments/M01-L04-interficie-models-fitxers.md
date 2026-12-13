---
modul: M01
leccio: L04
titol: La interfície, els models i adjuntar fitxers
durada_min: 20
nivell: basic
objectius:
  - Situar els elements principals de la pantalla
  - Entendre què són els models i quan canviar-lo
  - Adjuntar un PDF i un Excel i fer-hi preguntes
material: [05-material-practica/documents/fitxa-tecnica-ficticia.pdf, 05-material-practica/excels/llista-preus-costos-2026.xlsx]
---

# La interfície, els models i adjuntar fitxers

:::perque
La meitat de la potència de Claude ve de poder-li donar **els teus documents**: una fitxa tècnica, un Excel de vendes, un fil de mails. En lloc d'explicar-li-ho tot, li ho adjuntes i li preguntes. Això t'estalviarà hores.
:::

## Un tomb per la pantalla

[CAPTURA: pantalla principal de Claude amb els elements numerats]

1. **New chat** (xat nou, a dalt a l'esquerra): comença una conversa en blanc. Fes-ne una per tema.
2. **Chats / Recents**: l'historial. Pots buscar-hi converses antigues.
3. **Projects** (projectes): carpetes amb context fix (mòdul 5).
4. **La caixa de text**: on escrius. A sota o al costat hi ha:
   - **+** (o el clip): adjuntar fitxers, fotos, i altres opcions.
   - **El micròfon**: dictar.
   - **El selector de model**: el nom del model (per exemple "Opus").
5. **El teu nom** (a baix a l'esquerra): **Settings** (configuració), pla, privacitat, idioma.

:::consell
**En quin idioma veuràs els menús?** La interfície de Claude **no existeix en català**. Pots deixar-la en anglès o posar-la en castellà: clica el teu nom (a baix a l'esquerra) i busca l'apartat **Language** → **Español (España)**. Al curs posem sempre el nom del botó **en anglès** (com surt a la documentació oficial) i què vol dir. Escriure-li i que et respongui en català funciona perfectament, sigui quin sigui l'idioma dels menús.
:::

:::consell
**Una conversa per tema.** Si barreges la preparació del client A amb la reclamació del client B a la mateixa conversa, Claude es pot confondre. Tema nou → **New chat**.
:::

## Els models: quin triar?

Claude té diverses "versions del cervell", anomenades **models**. A desembre de 2026, al pla Pro trobaràs principalment:

- **Opus**: el més capaç dels inclosos al pla Pro. És el que recomanem per a quasi tot (si és el que et surt per defecte, no cal tocar res).
- **Sonnet**: molt bo i més àgil; consumeix menys límit d'ús.
- **Haiku**: el més ràpid i lleuger, per a coses senzilles.
- **Fable**: el més avançat, però al pla Pro **no entra en el límit del pla**: només es pot fer servir pagant crèdits d'ús (*usage credits*) a part. No et cal.

:::consell
**No et compliquis: deixa el model per defecte.** Si un dia veus que t'apropes al límit d'ús, canvia a Sonnet per a les tasques senzilles (reescriure mails, traduir). Els noms i versions canvien sovint; el que veus al selector és el que val.
:::

## Adjuntar fitxers

Pots adjuntar **PDF, Word, Excel, CSV, text, fotos** i més. Fins a **20 fitxers per conversa**, i els PDF fins a 1.000 pàgines.

:::compte
El teu portàtil és de l'empresa i el teu compte de Claude és personal. Adjuntar un fitxer vol dir **treure'l dels sistemes de l'empresa**. Per ara, adjunta **només els fitxers ficticis del curs** (`05-material-practica`). Al mòdul 3 aprendràs què pots pujar de la teva feina real i com anonimitzar-ho. I **no pugis mai fitxers directament de carpetes de xarxa, SharePoint o OneDrive de l'empresa**.
:::

:::compte
Per treballar amb **Excels** cal tenir activada l'opció d'**execució de codi i creació de fitxers**. Ves a **el teu nom → Settings → Capabilities** (configuració → capacitats) i comprova que està activat **Code execution and file creation** (en algunes versions es diu **Create and edit files**).
[CAPTURA: Settings → Capabilities amb l'interruptor "Code execution and file creation" activat]
:::

:::exercici
Pregunta a un PDF (5 minuts):

1. Obre un **New chat**.
2. Clica **+** → **Add files** (afegir fitxers), o arrossega'l a la caixa, i tria `05-material-practica/documents/fitxa-tecnica-ficticia.pdf`.
3. Enganxa aquest prompt:
:::

:::prompt
Llegeix aquesta fitxa tècnica i fes-me un resum per a un comprador no tècnic: per a què serveix el producte, 3 avantatges principals, condicions d'emmagatzematge i qualsevol advertència de seguretat. Màxim 10 línies. Indica la pàgina d'on treus cada dada.
:::

:::exercici
4. Comprova una de les dades obrint el PDF a la pàgina que t'indica. Coincideix?
:::

:::exercici
Pregunta a un Excel (10 minuts):

1. **New chat**. Adjunta `05-material-practica/excels/llista-preus-costos-2026.xlsx` (és fictici).
2. Enganxa:
:::

:::prompt
Aquest Excel és una llista de preus i costos de productes químics. Digues-me:
1. Quants productes hi ha i quines columnes té.
2. Els 5 productes amb més marge en percentatge.
3. Els 3 productes amb menys marge, i si n'hi ha cap per sota del 10%.
Presenta-ho en una taula i explica com has calculat el marge.
:::

:::exercici
3. Obre l'Excel tu mateix i comprova un dels marges a mà (o amb una fórmula). Coincideix?
4. Fes-li una pregunta de seguiment: *"Si el cost de tots els productes puja un 5% i no toquem preus, quins quedarien per sota del 10% de marge?"*
:::

:::quiz
P: Quin model has de fer servir normalment al pla Pro?
- [x] Opus, el més capaç dels inclosos al pla
- [ ] Sempre Fable, que és el millor
- [ ] Sempre Haiku, que és més ràpid
Explicació: Opus és el més capaç dels que entren al pla Pro. Fable al pla Pro només funciona amb crèdits que pagues a part, i Haiku és per a coses molt senzilles.
:::

:::quiz
P: Vols preparar una oferta per al client A i resumir una reclamació del client B. Com ho fas?
- [ ] Tot a la mateixa conversa, així és més ràpid
- [x] Una conversa per a cada tema
Explicació: Una conversa per tema evita que barregi informació d'un client amb un altre.
:::

:::quiz
P: Claude et diu que un producte té un 23% de marge a l'Excel. Què fas abans de fer-ho servir en una negociació?
- [ ] Res, els càlculs de la IA són perfectes
- [x] Comprovar-ho a l'Excel original
Explicació: Llegeix bé els fitxers, però pot equivocar-se de columna o de fila. Les xifres que faràs servir, verifica-les.
:::

## Victòria

Ja saps moure't per Claude i fer-li preguntes sobre els teus documents. Acabes de fer en 2 minuts una anàlisi de marges que abans et costava mitja hora. **Marca la lliçó i el mòdul com a fets!**

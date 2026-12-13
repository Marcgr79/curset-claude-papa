---
modul: M11
leccio: L05
titol: Claude in Chrome i bones pràctiques de permisos
durada_min: 20
nivell: avancat
objectius:
  - Instal·lar Claude in Chrome i fer una primera tasca al navegador
  - Entendre els modes de permisos (Manual, Auto, Skip) i quan fer servir cadascun
  - Aplicar les 9 regles d'or per treballar amb Cowork sense ensurts
material: []
---

# Claude in Chrome i bones pràctiques de permisos

:::perque
Moltes feines passen al navegador: buscar la fitxa d'un client al web, revisar preus publicats de commodities, omplir un formulari de registre a una fira. Claude in Chrome les pot fer per tu, clicant i escrivint com ho faries tu. Com que actua en nom teu, aquesta lliçó és tant sobre **com fer-ho** com sobre **com mantenir el control**.
:::

## Què és Claude in Chrome

És una extensió del navegador **Google Chrome** que permet a Claude veure pàgines, clicar, escriure i navegar. La pots fer servir des d'un panell lateral dins de Chrome, o des de Cowork.

- Disponible als plans de pagament (Pro inclòs).
- **Només a Google Chrome.** No funciona a Edge (el navegador que ve amb Windows) ni al mòbil.

:::compte
Al portàtil de l'empresa, és molt possible que **IT tingui bloquejades les extensions de Chrome** o que no et deixi crear perfils nous, o fins i tot que Chrome no estigui instal·lat. Si a la Chrome Web Store el botó surt desactivat o et diu que "l'administrador ha bloquejat" l'extensió, **no ho intentis saltar**: és la decisió d'IT. Ja ho vas preguntar al mail de la lliçó 1.

**Pla B:** fes servir el **navegador integrat** de l'app de Claude (Cowork el fa servir per defecte), o fes aquesta lliçó al portàtil de casa. I mai facis servir Claude in Chrome en webs de l'empresa (intranet, CRM, ERP) amb el compte personal.
:::

:::consell
L'app d'escriptori de Claude ja porta un **navegador integrat** que Cowork fa servir per defecte per a tasques web senzilles. Claude in Chrome és útil quan vols que Claude treballi al **teu** Chrome, amb les webs on ja tens la sessió oberta. Si prefereixes que Cowork faci servir Chrome: **Settings → Cowork → Preferred browser**.
:::

## Pas 1 — Instal·la-la (5 minuts)

:::compte
**Abans d'instal·lar: crea un perfil de Chrome nou només per a Claude** (icona del teu perfil a dalt a la dreta de Chrome → **Afegeix** → nom "Claude"). En aquest perfil **no** iniciïs sessió al banc, a la intranet de l'empresa ni a res delicat. Claude fa captures del que veu a les pestanyes que fa servir; com menys coses sensibles hi hagi, millor.
:::

1. Obre Chrome amb el perfil "Claude".
2. Ves a la **Chrome Web Store** i busca **Claude** (de l'editor Anthropic). Clica **Add to Chrome** (Afegeix a Chrome).
3. Inicia sessió amb el teu compte de Claude.
4. Fixa-la a la barra: icona de la **peça de trencaclosques** → xinxeta al costat de **Claude**.
5. Accepta els permisos que demana (control de pestanyes, captures de pantalla, llegir pàgines). Són els que necessita per poder actuar.

Per fer-la servir des de l'app d'escriptori: **Settings → Customize → Connectors → Claude in Chrome → Configure** i activa-la. Després, a cada conversa o tasca: **+ → Connectors → Claude in Chrome**.

[CAPTURA: barra de Chrome amb la icona de Claude fixada i el panell lateral obert]

## Pas 2 — Els modes de permisos (5 minuts)

Tant a Cowork com al panell de Chrome pots triar com de lliure deixes Claude. Es canvia al **selector de mode de la caixa de text**:

| Mode | Què fa | Quan fer-lo servir |
|---|---|---|
| **Manual** (aprovació manual) | Claude et demana permís abans de cada acció; tu cliques **Allow** o **Deny** | **Per començar**, webs noves, qualsevol cosa amb dades o enviaments |
| **Auto** (aprovació automàtica) | Claude treballa sol i un control automàtic revisa cada acció i bloqueja les perilloses | Feines que ja coneixes, en webs de confiança, quan pots revisar el resultat |
| **Skip** (saltar aprovacions) | No es revisa res | **Gairebé mai.** Només si confies totalment en cada fitxer, web i connector implicat |

:::compte
El panell lateral de Chrome **comença en mode automàtic**, i a Cowork el mode **Auto** també s'està convertint en el mode per defecte. Les primeres setmanes, canvia'l a **Manual** amb el selector de mode: veuràs cada pas i aprendràs com treballa Claude. El canvi es queda guardat per a les properes vegades.
:::

## Pas 3 — Prova-ho (5 minuts)

Amb el mode manual activat, obre el panell de Claude a Chrome i copia:

:::prompt
Busca a internet les 3 properes fires internacionals del sector químic o de detergents i cosmètica a Europa (2027). Per a cadascuna, obre la seva web oficial i dona'm: nom, ciutat, dates, preu de l'entrada de visitant si hi surt, i l'enllaç. Fes-me una taula. No omplis cap formulari ni et registris a res.
:::

Observa com et demana permís per obrir cada web. Clica **Allow** quan tingui sentit.

## Les 9 regles d'or de Cowork i Claude in Chrome

1. **Permisos justos**: una carpeta de treball dedicada, només els connectors que necessita aquella tasca.
2. **Comença en manual.** Passa a Auto només per a feines que ja has vist funcionar bé.
3. **Llegeix el pla** abans d'aprovar-lo. És el moment més barat per corregir.
4. **Treballa amb còpies** dels fitxers importants. Mai originals únics.
5. **"No esborris res"** al prompt, i **Deny** si et demana esborrar quan no ho esperaves.
6. **Enviar mails, comprar o registrar-se: sempre amb el teu Allow.** Ets tu el responsable del que s'envia o es compra en nom teu.
7. **Desconfia del contingut.** Una web, un PDF o un mail poden contenir instruccions amagades per enganyar Claude. Si de cop parla de temes que no toquen, obre webs que no has demanat o et demana dades sensibles: **atura la tasca**.
8. **Zones prohibides**: banca, inversions, contractes, dades mèdiques, comptes de feina amb informació confidencial i pàgines amb dades personals d'altres persones. Per a això, Claude no.
9. **Portàtil de l'empresa = vistiplau d'IT.** Res d'instal·lar, connectar carpetes de xarxa, OneDrive o correu de l'empresa sense la seva autorització. Amb el compte personal, només material fictici.

:::exercici
1. Crea el perfil de Chrome "Claude" i instal·la-hi l'extensió. Si IT ho té bloquejat, fes la lliçó amb el navegador integrat de Cowork o al portàtil de casa.
2. Posa el mode en manual.
3. Fes la tasca de les fires. Quantes vegades t'ha demanat permís?
4. Connecta Claude in Chrome a l'app d'escriptori i repeteix una tasca semblant des de Cowork: "Busca el web de l'empresa fictícia que vulguis i resumeix-me què fabriquen".
5. Escriu les 9 regles d'or a la teva manera, en 3 línies, i enganxa-les a les instruccions del teu Projecte "La meva feina" (mòdul M5).
:::

:::quiz
P: Pots fer servir Claude in Chrome amb Microsoft Edge?
- [ ] Sí, Edge i Chrome són iguals
- [x] No, només funciona a Google Chrome
- [ ] Sí, però només al mòbil
Explicació: L'extensió només és compatible amb Google Chrome, ni amb altres navegadors basats en Chromium ni amb mòbils.
:::

:::quiz
P: Al portàtil de l'empresa, la Chrome Web Store diu que l'administrador ha bloquejat l'extensió de Claude. Què fas?
- [ ] La instal·lo amb un altre perfil o un altre navegador per saltar-me el bloqueig
- [x] Ho respecto i faig servir el navegador integrat de Cowork o el portàtil de casa
- [ ] Desinstal·lo les altres extensions perquè hi càpiga
Explicació: El bloqueig és una decisió d'IT. Tens alternatives que no comprometen la seguretat de l'empresa.
:::

:::quiz
P: Fas servir Claude in Chrome per primera vegada en una web nova. Quin mode tries?
- [x] Manual: aprovo cada acció
- [ ] Auto: que vagi fent
- [ ] Skip: així no em molesta
Explicació: Amb webs i tasques noves, el mode manual et deixa veure què fa i aturar-lo si cal.
:::

:::quiz
P: Per què és bona idea un perfil de Chrome separat per a Claude?
- [ ] Perquè va més ràpid
- [x] Perquè així Claude no té a l'abast les teves sessions obertes al banc, a la intranet o a altres webs sensibles
- [ ] Perquè si no, no s'instal·la
Explicació: Claude veu i fa captures de les pestanyes amb què treballa. Un perfil net redueix el risc.
:::

:::quiz
P: Durant una tasca, Claude obre una web que no li has demanat i et demana el número de la targeta. Què fas?
- [ ] Li dono, deu ser necessari per acabar
- [x] Aturo la tasca: és un senyal que algun contingut l'està intentant manipular
- [ ] Passo a mode Skip perquè acabi
Explicació: Webs inesperades i peticions de dades sensibles són els senyals d'alerta que la documentació de Claude demana vigilar.
:::

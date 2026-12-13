---
modul: M10
leccio: L05
titol: Millorar, desar i compartir els teus artifacts
durada_min: 15
nivell: intermedi
objectius:
  - Demanar canvis a un artifact sense espatllar-lo
  - Trobar els teus artifacts quan els necessitis
  - Compartir un artifact amb un enllaç o amb una persona concreta, i deixar de compartir-lo
  - Saber què no s'ha de compartir mai
material: []
---

# Millorar, desar i compartir els teus artifacts

:::perque
Una eina bona creix amb l'ús: avui hi afegeixes el transport, demà el recàrrec energètic. I quan funciona bé, la voldràs ensenyar a un company o al teu cap. Aquí aprens a fer-ho bé, i sobretot de manera segura.
:::

## 1. Millorar per passos (5 minuts)

La regla d'or: **un canvi o dos per missatge**, i prova'ls abans de demanar-ne més. Si en demanes deu de cop, és més fàcil que alguna cosa es trenqui.

Frases que funcionen molt bé:
- "Afegeix un camp per a ... i que se sumi al cost total."
- "Mou els resultats a dalt i fes-los més grans."
- "El botó ... no fa res. Arregla-ho."
- "Torna a la versió d'abans, l'últim canvi no m'agrada."

:::consell
Claude guarda les versions de l'artifact dins la conversa. Si un canvi no t'agrada, pots tornar enrere amb les fletxes de versió del panell de l'artifact o simplement demanant-li "torna a la versió anterior". [CAPTURA: selector de versions a la part superior del panell de l'artifact]
:::

## 2. Retrobar els teus artifacts (2 minuts)

- **Posa nom a la conversa**: clica el títol de la conversa a dalt i escriu, per exemple, "EINA — Calculadora de marge". Així la trobaràs amb el cercador.
- **Llista d'artifacts**: al menú de l'esquerra, apartat **Artifacts** (o a claude.ai/artifacts), hi trobes els que has creat i compartit.
- Si treballes dins d'un **Projecte** (mòdul M5), crea-hi les eines: queden totes juntes.

## 3. Compartir (5 minuts)

Amb un compte personal (Pro o Max), els passos són:

1. Obre l'artifact a l'**ordinador** (app d'escriptori o claude.ai). Des del mòbil no es poden canviar els permisos de compartició.
2. Clica **Share** (Compartir), a dalt a la dreta del panell de l'artifact.
3. A **Who has access** (Qui hi té accés), tria:
   - **Only you** (Només tu): ningú més el veu. És l'opció per defecte.
   - **Anyone with the link** (Qualsevol amb l'enllaç): qui tingui l'enllaç el pot obrir; la majoria d'artifacts s'obren fins i tot sense compte de Claude.
4. Copia l'enllaç i envia'l per mail o WhatsApp.

També pots **convidar una persona concreta pel seu correu** (funció en beta): escriu l'adreça a dalt del menú Share, tria el nivell d'accés (**Viewer** = només veure, **Commenter** = comentar, **Editor** = modificar) i clica **Invite**.

[CAPTURA: menú Share d'un artifact amb les opcions "Only you" i "Anyone with the link"]

:::consell
Alguns artifacts antics (o creats en una conversa normal) mostren un botó **Publish** en lloc de **Share**. Funciona semblant: crea un enllaç públic. Però compte: **si el despubliques (Unpublish), ja no el podràs tornar a publicar**, i es perden les dades que hagi guardat.
:::

## 4. Deixar de compartir

Obre l'artifact → **Share** → tria **Only you**. Per treure una persona convidada, clica el seu nivell d'accés → **Remove**.

:::compte
**Esborrar la conversa no garanteix que es deixi de compartir l'artifact.** Si vols que ningú més el vegi, posa'l a "Only you" o esborra l'artifact mateix.
:::

:::compte
**Regla fixa: mai comparteixis un artifact que contingui dades de l'empresa** (costos, preus reals, clients, imports, marges), ni amb un enllaç ni per invitació, ni tan sols amb un company de feina. Treballes amb un compte personal, i les dades de l'empresa no hi han de sortir. A més, abans de compartir qualsevol cosa, pregunta't: si aquest enllaç acabés en mans d'un competidor, passaria res? Tot el que hi ha dins l'artifact (costos, clients, imports, marges) ho veurà qui tingui l'enllaç. Comparteix només eines **buides** o amb dades d'exemple inventades. I obre només artifacts que t'enviï gent de confiança, com faries amb un fitxer adjunt.
:::

Un truc per compartir amb seguretat:

:::prompt
Fes una còpia d'aquest artifact per compartir amb els companys: treu totes les dades reals, deixa els camps buits o amb valors d'exemple inventats, i afegeix a dalt una línia "Eina orientativa. Valideu sempre el preu final amb el sistema oficial."
:::

:::exercici
1. Agafa la calculadora de la lliçó 2 i demana-li 2 millores (una per missatge). Prova-les.
2. Posa nom a la conversa: "EINA — Calculadora de marge".
3. Demana la "còpia per compartir" amb el prompt de dalt.
4. Comparteix la còpia amb **Anyone with the link** i envia l'enllaç a algú de la família. Que et confirmi que l'obre.
5. Ara deixa de compartir-la (**Only you**) i demana-li que torni a provar l'enllaç. Ja no hauria de funcionar.
6. Recupera el càlcul setmanal que vas apuntar a la lliçó 1 i crea'n l'eina. És la teva primera eina 100 % pròpia!
:::

:::quiz
P: Vols afegir 6 millores a la calculadora. Com ho fas?
- [ ] Totes en un sol missatge, així va més ràpid
- [x] Una o dues per missatge, provant-les cada vegada
- [ ] Demano una calculadora nova cada vegada
Explicació: Pocs canvis per missatge = fàcil veure què falla i tornar enrere si cal.
:::

:::quiz
P: Has compartit un dashboard amb "Anyone with the link" i després esborres la conversa. Ja és privat?
- [ ] Sí, esborrar la conversa ho esborra tot
- [x] No necessàriament: has de posar-lo a "Only you" o esborrar l'artifact
- [ ] Sí, els enllaços caduquen en 24 hores
Explicació: La documentació de Claude avisa que esborrar el xat pot no aturar la compartició. Fes-ho des de Share.
:::

:::quiz
P: Pots canviar els permisos de compartició d'un artifact des de l'app del mòbil?
- [ ] Sí, igual que a l'ordinador
- [x] No, s'ha de fer des de l'ordinador (app d'escriptori o claude.ai)
- [ ] Només si tens el pla Max
Explicació: A l'app d'iOS i Android pots veure artifacts, però la compartició es gestiona a l'ordinador.
:::

:::quiz
P: Quina és la manera segura de passar la teva calculadora a un company?
- [ ] Enviar l'enllaç de la versió amb els costos reals
- [x] Fer-ne una còpia sense dades reals i compartir aquesta còpia
- [ ] Fer una captura de pantalla amb els números
Explicació: El company rep l'eina, no les teves dades. Cadascú hi posa els seus números.
:::

:::quiz
P: El teu cap et demana l'enllaç del dashboard que has fet amb les vendes reals de l'equip. Què fas?
- [ ] L'hi envio: és de la mateixa empresa
- [ ] L'hi comparteixo per invitació de correu, que és més segur
- [x] No el comparteixo: un artifact amb dades de l'empresa no es comparteix des del meu compte personal. Li proposo fer-lo amb les eines de l'empresa o amb un compte de Claude d'empresa
Explicació: El compte és personal, i les dades de l'empresa no hi han de sortir, ni tan sols cap a companys. Si l'eina és útil, és un bon argument per demanar a l'empresa un compte de Claude d'empresa (Team o Enterprise).
:::

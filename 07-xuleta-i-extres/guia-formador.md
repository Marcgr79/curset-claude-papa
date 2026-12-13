---
titol: Guia del formador
descripcio: Per a qui acompanya el curs. Preparació, primera sessió, seguiment setmanal i com desencallar.
---

# Guia del formador

Aquesta guia és per a tu, que acompanyaràs el teu pare en el curs. No cal que siguis expert en Claude: el curs ho explica tot. La teva feina és **preparar el terreny**, fer bé la **primera sessió** i **ser-hi cada setmana** perquè no es desanimi.

:::perque
El que fa que algú de 57 anys adopti una eina nova no és el contingut, sinó tres coses: una **victòria útil el primer dia**, **algú a qui preguntar** sense vergonya, i veure que li **estalvia temps de veritat** a la feina. Tu ets la segona.
:::

---

## 1. Checklist abans de començar

Fes-ho la setmana abans de la primera sessió. Calcula-hi 1 hora.

### 1.1 El compte de Claude

- [ ] **Compte personal**, amb el **correu personal** del teu pare (Gmail o similar). **Mai el correu de l'empresa.**
- [ ] **Pla Pro, mensual.** Ho paga ell, amb la seva targeta personal (o li ho regales tu). Res de targeta corporativa ni de factura a nom de l'empresa. Max (~100 $/mes) només si al cap de 3–4 setmanes, amb Cowork, es queda curt sovint. Detalls a la lliçó M01-L01.
- [ ] Pots crear el compte abans o fer-ho junts a la primera sessió (M00-L01 ho explica en 3 minuts). **Recomanació: crea'l abans**, perquè el primer dia no se'n vagin 10 minuts en codis de verificació.
- [ ] **Privacitat:** a **Configuració → Privacitat**, desactiva **"Ajuda a millorar Claude"** (*Help improve Claude*). Ho tornareu a veure junts a M03-L04.
- [ ] Apunta el correu i com es fa l'inici de sessió (Google o codi per correu) en un lloc on ell ho trobi. **No apuntis cap contrasenya en paper.**

### 1.2 L'app del mòbil

- [ ] Comprova quin mòbil té (iPhone o Android) i que hi tingui espai.
- [ ] L'app es diu **Claude** i l'editor ha de ser **Anthropic**. La instal·lareu junts el primer dia (és part del guió).
- [ ] Si fa servir el mòbil de l'empresa, el mateix que amb el portàtil: pregunta primer si hi pot instal·lar apps. Si té mòbil personal, millor aquest.

### 1.3 El mail a IT

El portàtil del teu pare és **de l'empresa**. Abans d'instal·lar res, ha de preguntar a informàtica. **L'ha d'enviar ell, des del seu correu de feina.** Tu l'hi pots deixar preparat. Aquest és el text (en castellà, perquè és la llengua habitual amb IT; adapta-ho si cal):

> **Asunto:** Consulta sobre uso de Claude (IA) en mi portátil
>
> Hola,
>
> Me gustaría empezar a usar Claude, el asistente de IA de Anthropic, para tareas que no implican datos confidenciales: redactar y traducir correos genéricos, preparar presentaciones con información pública y buscar información del sector. Lo usaría con una cuenta personal.
>
> Antes de hacer nada, quería consultaros:
>
> 1. ¿Puedo usar claude.ai desde el navegador del portátil?
> 2. ¿Puedo instalar la aplicación de escritorio de Claude (claude.com/download o Microsoft Store)? Si es posible, ¿la instaláis vosotros o la descargo del Portal de empresa?
> 3. Más adelante me interesaría usar Cowork, una función de la app que trabaja con archivos locales y necesita la virtualización activada. ¿Sería viable?
> 4. ¿Tenemos una política sobre el uso de herramientas de IA? ¿Dónde puedo consultarla?
> 5. ¿La empresa tiene o prevé tener cuentas corporativas de Claude u otra herramienta de IA aprobada?
>
> Gracias de antemano.
>
> Un saludo,
> [Nom del teu pare]

:::consell
La lliçó M01-L02 té un prompt perquè ell mateix escrigui aquest mail amb Claude. Si vols, feu-ho així a la primera sessió: és una segona victòria.
:::

**Què fer segons el que contesti IT:**

| Resposta d'IT | Què feu |
|---|---|
| **"Sí, pots instal·lar l'app"** | Instal·leu-la com diguin (sovint des del **Portal d'empresa** / *Company Portal*). Segueix el pla tal qual. Per a Cowork (M11) caldrà tornar a preguntar per la virtualització. |
| **"Només el navegador"** | claude.ai al navegador per a M0–M10. Per a **Cowork (M11) i Claude Code (M14)**: al portàtil de casa, si en té, i **només amb el material fictici del curs**. |
| **"No" o la web està bloquejada** | Tot el que es pugui, **al mòbil** (M0, M2, M4, M5, mails). La resta, al **portàtil de casa** amb material fictici. No intenteu saltar cap bloqueig. |
| **"Tenim una eina d'IA aprovada / compte d'empresa"** | Perfecte. Per a **dades reals de feina, fa servir el compte d'empresa** i la seva política. El compte personal queda per a les pràctiques del curs. Pregunta si el compte d'empresa té Cowork i connectors: si és així, el curs val igual. |
| **"Hi ha una política d'IA"** | Llegiu-la junts. **Si és més estricta que el semàfor de M3, mana la política.** |
| **No responen en una setmana** | Continueu amb el pla B (navegador o mòbil) i que ell els torni a escriure. No s'instal·la res sense resposta. |

:::compte
Passi el que passi: **no connectar el correu, el calendari ni el Drive de l'empresa** al compte personal, i **Cowork només amb carpetes de material fictici o anonimitzat**, mai carpetes de xarxa ni de OneDrive de l'empresa.
:::

### 1.4 Com fer-li arribar la web del curs

La web és `06-web-curs/index.html`. S'obre amb doble clic, sense internet ni instal·lar res. Però els enllaços als fitxers de pràctica **necessiten l'estructura de carpetes del curs**.

- [ ] **Opció recomanada:** comprimeix la carpeta sencera del curs en un `.zip` (com a mínim `05-material-practica`, `06-web-curs` i `07-xuleta-i-extres`) i passa-l'hi amb un **llapis USB** o pel **núvol personal**. Descomprimeix-la a l'Escriptori i crea-li una drecera a `06-web-curs/index.html`.
- [ ] **Al portàtil de l'empresa**, és possible que no deixi descomprimir fitxers que arriben d'un USB o del correu personal. En aquest cas, posa la web en un **ordinador de casa**, o obre només `index.html` (les lliçons funcionen; els fitxers de pràctica caldrà passar-los a part).
- [ ] **Al mòbil**, la web es pot obrir, però és incòmoda per fer el curs. Fes servir el mòbil per a Claude, no per a la web.
- [ ] El **progrés** (lliçons fetes) es desa **al navegador de cada ordinador**. Si canvia d'ordinador, el progrés no el segueix. Recomana-li fer el curs sempre al mateix ordinador i navegador.
- [ ] Imprimeix la **xuleta** (`xuleta.pdf`) i el **kit d'arrencada** (`kit-arrencada.pdf`) per donar-los-hi el primer dia.

### 1.5 Les 22 captures de pantalla

Les lliçons de Fonaments (M0–M5) tenen requadres "aquí anirà una captura". Fes-les amb **el compte del teu pare** (o un de prova), **en l'idioma en què tindrà l'app**, i sense que hi surtin dades personals. Guarda-les al costat de cada lliçó (p.ex. `01-fonaments/captures/M00-L01-1.png`) i substitueix el marcador `[CAPTURA: ...]` per la imatge.

| Lliçó | Captures | Què ha de sortir |
|---|---|---|
| M00-L01 Primera victòria | 2 | Pantalla d'inici de claude.ai ("Continuar amb Google" / "amb el correu"); resposta de Claude amb la icona Copiar |
| M01-L01 Compte i pla | 2 | Menú del perfil amb Configuració i facturació; selector de plans Pro i Max |
| M01-L02 App de Windows | 2 | claude.com/download amb el botó Windows; app d'escriptori oberta amb la llista de converses |
| M01-L03 App del mòbil | 3 | L'app a la botiga (editor Anthropic); llista de converses al mòbil; widget a la pantalla d'inici |
| M01-L04 Interfície | 2 | Pantalla principal amb elements numerats; opció "Execució de codi i creació de fitxers" activada |
| M03-L03 Anonimitzar | 1 | Excel amb la finestra Buscar i reemplaçar |
| M03-L04 Privacitat | 3 | Configuració → Privacitat amb "Ajuda a millorar Claude"; secció de Memòria; botó d'incògnit en un xat nou |
| M04-L01 Veu i dictat | 1 | Caixa de text del mòbil amb el micròfon i l'ona de so |
| M04-L02 Fotos | 1 | Menú del botó + al mòbil (Càmera, Fotos, Fitxers) |
| M05-L01 Què és un projecte | 1 | Pàgina d'un projecte amb Instruccions, Coneixement i converses |
| M05-L02 Crear "La meva feina" | 2 | Formulari de nou projecte; instruccions enganxades amb el botó Desa |
| M05-L03 Afegir coneixement | 1 | Coneixement del projecte amb el botó + i tres fitxers |
| M05-L04 Memòria | 1 | Configuració de la memòria amb el resum i els botons d'editar |

:::consell
Mentre fas les captures, **comprova els noms dels botons**. La interfície de Claude canvia sovint: si un botó té un altre nom, corregeix la lliçó. La resta de mòduls (M6–M15) també tenen marcadors de captura: no són imprescindibles per començar.
:::

---

## 2. La primera sessió (45 minuts, presencial)

**Objectiu:** que surti de la sessió havent resolt **una cosa real de la seva feina** i amb Claude al mòbil. Res de teoria.

**Abans:** compte creat i pla Pro actiu; portàtil amb claude.ai obert al navegador (o l'app, si IT ja ha dit que sí); el seu mòbil carregat; xuleta i kit d'arrencada impresos; demana-li que pensi **un mail que hagi d'enviar aquesta setmana**.

| Minuts | Què feu | Com |
|---|---|---|
| **0–5** | **Per què** | Pregunta-li quines feines li roben més temps (mails, Excels, preparar visites). Apunta-les: són els teus exemples de tot el curs. Explica en una frase: *"Claude és com un becari molt brillant: ho fa ràpid, però li has d'explicar bé què vols i revisar el que et dona."* |
| **5–15** | **Primera victòria (M00-L01)** | Obriu la lliçó M00-L01 a la web. **Que teclegi ell**, tu no toquis el ratolí. Feu el mail d'exemple (l'Ana Ruiz i el retard del Vallacryl), i després el canvi: "ara en castellà i més curt". Fes-li notar que no ha calgut tornar a començar. |
| **15–25** | **El seu mail real** | Agafeu el mail que ha pensat. Abans d'enganxar-lo, **canvieu noms i preus** ("Client A", "el producte X"): és la primera regla del semàfor (M3). Que demani almenys un canvi. Que el copiï i, si vol, l'enviï de veritat. **Aquesta és la victòria.** |
| **25–40** | **Claude al mòbil** | Instal·leu l'app **Claude** (editor Anthropic) i entreu amb **el mateix correu**. Ensenya-li que hi ha les mateixes converses. Proveu dues coses: **(1) dictar** amb el micròfon: "Escriu un mail per dir a [nom] que arribo 15 minuts tard"; **(2) una foto** d'una targeta de visita o d'un document: "Passa a net aquesta targeta". Comproveu també que "Ajuda a millorar Claude" estigui desactivat. |
| **40–45** | **El pla i el primer pas** | Dona-li la **xuleta** i el **kit d'arrencada**. Ensenya-li la web: on és el pla d'estudi, el botó Copiar i el botó "Marca com a feta". Acordeu **l'hora fixa** dels 30 minuts diaris i **el dia del vostre seguiment setmanal**. Si cal, que enviï el **mail a IT**. |

:::compte
**No el corregeixis mentre escriu**, encara que tingui faltes o el prompt sigui curt. Deixa que vegi el resultat i, després, suggereix-li una millora ("prova de dir-li per a qui és"). Que la primera experiència sigui d'èxit, no d'examen.
:::

**Després de la sessió:** envia-li un missatge curt el mateix vespre: *"Com t'ha anat el mail?"*. I l'endemà, recorda-li la lliçó del dia.

---

## 3. Seguiment setmanal (5 setmanes + repte)

**Format:** 15 minuts, sempre el mateix dia (p.ex. diumenge al vespre o dilluns al migdia), per telèfon o en persona. Amb el pla d'estudi davant.

### Les 4 preguntes de cada setmana

1. **"Ensenya'm una cosa que hagis fet amb Claude aquesta setmana per a la feina."** (Que t'ho ensenyi, no que t'ho expliqui.)
2. **"Quant temps creus que t'ha estalviat?"** (Ajuda'l a veure-ho en minuts.)
3. **"On t'has encallat o què t'ha donat un resultat dolent?"** (Mireu-ho junts.)
4. **"Què faràs la setmana que ve?"** (Mireu el pla i trieu la feina real que hi aplicarà.)

### Què comprovar cada setmana

| Setmana | Mòduls | Comprova que... |
|---|---|---|
| **1** | M0, M1, M2, M3 (inici) | Fa servir Claude per a mails reals. Ha enviat el mail a IT. Fa servir COFT (context, objectiu, format, to). |
| **2** | M3, M4, M5, M6 | "Ajuda a millorar Claude" està desactivat. **Té creat el Projecte "La meva feina"** amb instruccions. Fa servir el mòbil (dictat, fotos). Anonimitza abans d'enganxar. |
| **3** | M6, M7, M8, M9 | Ha resolt un Excel real (anonimitzat). Ha preparat una visita o una presentació amb Claude. **Verifica les xifres i les fonts.** |
| **4** | M9, M10, M11, M12 | Té una calculadora o dashboard propi (artifact). Si IT ho permet, ha provat Cowork **amb material fictici**. Ha instal·lat la primera skill. |
| **5** | M12, M13, M14, M15 | Té les 4 skills i n'ha creat una. Té **el brief del dilluns** i una altra tasca programada funcionant. |
| **6 (repte)** | M15-L02, M15-L03 | Fa una missió cada dia i la registra. Feu junts el balanç final: què li ha estalviat més temps i què vol millorar. |

### Senyals que s'està encallant

- **Fa dies que no marca cap lliçó** a la web. → Truca'l. No preguntis "per què no ho fas?", sinó "on t'has quedat?".
- **Només fa les lliçons però no ho aplica a la feina.** → Busqueu junts una feina real d'aquesta setmana i feu-la amb Claude.
- **Diu "no m'ha funcionat" o "s'inventa coses".** → Mira el prompt que va fer. Gairebé sempre faltava context o un fitxer adjunt (veure secció 4).
- **Només el fa servir al mòbil o només per traduir.** → Bé per començar, però ensenya-li el Projecte i un Excel.
- **Es salta les lliçons de seguretat (M3).** → Són obligatòries abans de fer servir dades de feina. Feu-les junts.
- **Està desbordat ("és massa").** → Baixeu el ritme: 1 lliçó al dia. És millor acabar en 8 setmanes que abandonar a la 3.
- **Arriba sovint al límit d'ús.** → Normal a partir de Cowork. Valoreu el pla Max (M01-L01).

---

## 4. Errors típics del principiant i com desencallar-los

Són coses que passen gairebé a tothom al principi, tingui l'edat que tingui. La diferència és que algú que porta 30 anys fent bé la seva feina té menys paciència amb una eina que "no funciona". Per això cal desencallar-ho ràpid.

| Què passa | Per què | Com desencallar-ho |
|---|---|---|
| **Escriu com a Google**: "mail pujada preu" | Està acostumat al cercador. | Recorda-li el becari: *"Si li ho diguessis a un becari nou, què li explicaries?"* Fórmula COFT (M02-L01) i la xuleta. |
| **Comença una conversa nova per cada canvi** | Creu que si la resposta no és bona, cal tornar a començar. | Ensenya-li a dir "més curt", "més ferm" a la mateixa conversa (M02-L02). |
| **Es creu tot el que diu Claude** | Ho escriu molt bé i amb seguretat. | La regla: **Claude prepara, tu verifiques**. Feu junts l'exercici de M03-L05 (xifres) i de M09-L04 (fonts). |
| **No se'n refia gens** després d'un error | Un error l'ha decebut. | Explica-li que és com un becari: s'equivoca, però li estalvia el 80% de la feina. Ensenya-li "D'on ho has tret?" i "Comprova els càlculs des de zero". |
| **Enganxa dades reals de clients** | No hi pensa, o creu que no passa res. | Repàs del semàfor (M03-L02) amb un exemple seu. Sense renyar: ajuda'l a anonimitzar-lo en 2 minuts (M03-L03). |
| **No troba on és el que va fer ahir** | Té moltes converses soltes. | Que treballi **sempre dins el Projecte "La meva feina"** i que posi nom a les converses importants. |
| **No sap adjuntar un fitxer** o l'arrossega malament | Interfície nova. | Ensenya-li el clip (o el botó +) dues vegades i que ho faci ell la tercera. Captura a M01-L04. |
| **Té vergonya de parlar al mòbil** | No ho ha fet mai amb una màquina. | Que ho provi sol, al cotxe. Comença amb el dictat (escriu el que dius) abans del mode veu. |
| **Es perd amb la interfície** perquè ha canviat | Claude s'actualitza sovint. | Tranquil·litza'l: no és culpa seva. Que et faci una foto de la pantalla i ho mireu. Si un botó ha canviat de nom, actualitza la lliçó. |
| **"No tinc temps per al curs"** | Setmanes de viatges. | Que faci només la "Feina real" del dia des del mòbil. El curs espera. |
| **Vol fer-ho tot perfecte** abans de fer-lo servir de veritat | Perfeccionisme professional. | Que l'utilitzi per a feina real des del primer dia, encara que només sigui per a mails. Es perfecciona usant-lo. |
| **No entén una paraula** (artifact, skill, connector...) | Argot nou. | El **glossari** del curs. I que li pregunti a Claude: *"Explica'm què és X com si fos comercial."* |

:::consell
**La millor manera de desencallar-lo és una feina seva d'aquesta setmana.** Quan dubti, no li expliquis la teoria: obriu Claude i resoleu junts un mail o un Excel real. Quan vegi el resultat, ja no caldrà convèncer-lo.
:::

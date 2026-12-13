---
modul: M14
leccio: L01
titol: Què és Claude Code (i quan te'l mereixes)
durada_min: 15
nivell: avancat
objectius:
  - Trobar Claude Code dins l'app d'escriptori de Windows
  - Entendre la diferència entre xat, Cowork i Claude Code
  - Identificar una tasca teva on Claude Code valgui la pena
material: []
---

# Què és Claude Code (i quan te'l mereixes)

:::perque
Hi ha feines que fas igual cada mes: ajuntar Excels, recalcular marges amb els preus nous, preparar la mateixa taula per a la Montse. Amb el xat, cada mes ho has de tornar a demanar. Amb Claude Code, Claude et construeix **una eina** que ho fa sola, i el mes següent només cal clicar.
:::

## Tres maneres de treballar amb Claude

| | Xat | Cowork (M11) | Claude Code |
|---|---|---|---|
| **Què fa** | Conversa i crea documents | Fa tasques amb els teus fitxers i aplicacions | Crea **programes i eines** que fan la feina |
| **Resultat** | Un text, un Excel, un PPT | Una carpeta ordenada, un informe | Un petit programa que pots tornar a fer servir |
| **Exemple** | "Resumeix aquest Excel" | "Ordena la carpeta de Baixades i fes l'informe mensual" | "Fes-me una eina que ajunti cada mes tots els Excels de vendes i em tregui el resum" |
| **Per a tu** | Cada dia | Cada setmana | De tant en tant |

Una imatge: el **xat** és un becari que t'escriu coses; **Cowork** és un becari que et mou els fitxers; **Claude Code** és un becari que et construeix una màquina perquè la feina es faci sola.

## Abans de res: el portàtil de l'empresa

Claude Code pot **crear fitxers i executar programes** a l'ordinador. En un portàtil corporatiu això és just el tipus de cosa que IT vol controlar, i és possible que bloquegi alguna peça o que no et deixi instal·lar-ne.

Tens dues opcions:

1. **Parla amb IT.** Envia'ls un missatge com aquest (adapta'l):

:::prompt
Escriu-me un mail breu i cordial per al departament d'IT de la meva empresa. Vull saber si puc fer servir la pestanya "Code" (Claude Code) de l'app d'escriptori de Claude al meu portàtil de feina, amb el meu compte personal, només amb fitxers de pràctica ficticis d'un curs de formació. Explica que l'app recomana instal·lar Git per a Windows (i el necessita per a algunes funcions) i que executa petits programes en una carpeta que jo triï. Pregunta'ls si està permès, si cal que ho instal·lin ells, i si l'empresa té o preveu tenir un compte de Claude d'empresa.
:::

2. **Pla B: el portàtil de casa.** Si IT diu que no, o tarda, fes aquest mòdul al teu ordinador personal. Instal·la-hi l'app de Claude amb el mateix compte i copia-hi la carpeta `05-material-practica` (és tota inventada, no hi ha cap dada de l'empresa).

:::compte
Sigui on sigui, a Claude Code **mai** li donis fitxers reals de l'empresa, ni carpetes de xarxa o de OneDrive corporatiu. Tot el mòdul es fa amb material fictici.
:::

## On és

A l'**app d'escriptori de Claude**, a dalt, hi ha unes pestanyes. Una d'elles és **Code**. Això és Claude Code.

[CAPTURA: app de Claude per a Windows amb la pestanya "Code" destacada]

Quan hi entres:

1. Clica **+ New** (o **Ctrl+N**) per començar una sessió.
2. Tria on treballa: **Local** (al teu portàtil, amb els teus fitxers). Hi ha altres opcions (Cloud, SSH, WSL) que no et caldran.
3. Tria la **carpeta** on vols que treballi. **Sempre una carpeta concreta i petita**, mai tot el disc.
4. Escriu què vols, com al xat.

[CAPTURA: sessió nova a la pestanya Code amb l'entorn "Local" i la tria de carpeta]

:::compte
La primera vegada, l'app et pot recomanar instal·lar algun component addicional per a Windows, sobretot **Git per a Windows**. No és imprescindible per començar (sense Git, Claude Code fa servir PowerShell, que ja ve amb Windows), però va millor amb ell i algunes funcions avançades sí que el demanen. Al portàtil de casa, segueix l'enllaç oficial que et dona l'app. Al de l'empresa, **no instal·lis res pel teu compte**: és el moment de parlar amb IT (o de passar al pla B).
:::

## Els permisos: tu tens el control

Claude Code pot crear i modificar fitxers i executar programes al teu portàtil. Per això té **modes de permís**, que tries a sota la caixa de text:

- **Manual**: et demana permís per a cada acció. **El que faràs servir tu.**
- **Plan**: primer et proposa un pla i no toca res fins que dius que sí. Molt bo per començar.
- **Accept edits** / **Auto**: va més per lliure. Per a gent que ja hi té confiança.

[CAPTURA: selector de mode de permís a la pestanya Code amb "Manual" i "Plan" visibles]

:::compte
Quan Claude Code et demani permís, **llegeix què vol fer** abans de clicar. Si no ho entens, pregunta-li: "Explica'm en paraules senzilles què faràs i per què". Treballa sempre amb **còpies** dels fitxers, mai amb els originals.
:::

## Quan val la pena per a un comercial?

Sí, quan:
- Fas **la mateixa transformació** d'Excels cada setmana o cada mes.
- Vols una **petita eina** per a tu (per exemple, un generador d'ofertes que llegeix la llista de preus i et fa el PDF).
- Tens molts fitxers per processar de cop (50 fitxes tècniques per extreure'n dades).

No, quan:
- És una cosa d'un sol cop → **xat**.
- És una tasca amb els teus fitxers que no es repetirà igual → **Cowork**.

## Prova-ho ara: pregunta-li a ell

Obre la pestanya **Code**, crea una carpeta buida a l'Escriptori anomenada `proves-claude-code`, tria-la com a carpeta de treball i posa el mode **Plan**. Escriu:

:::prompt
Soc comercial de productes químics i no sé programar. Explica'm en 6 línies què podries fer per mi tu, Claude Code, que no pugui fer amb el xat normal. Dona'm 3 exemples concrets de la feina d'un Key Account Manager que gestiona Excels de preus i vendes. No creïs ni modifiquis cap fitxer.
:::

:::exercici
1. Decideix on faràs el mòdul: portàtil de l'empresa (amb el vistiplau d'IT) o portàtil de casa. Si cal, envia el mail a IT.
2. Troba la pestanya **Code** a l'app de Windows.
3. Crea la carpeta `proves-claude-code` a l'Escriptori i obre-hi una sessió **Local** en mode **Plan**.
4. Fes el prompt anterior.
5. Pensa en una tasca teva que es repeteixi cada mes amb Excels. Apunta-la: la pots fer amb Claude Code després de la L02.
:::

## Mini-test

:::quiz
P: Cada mes ajuntes 12 Excels de vendes i hi fas els mateixos càlculs. Quina eina és la millor a la llarga?
- [ ] El xat, enganxant-los cada mes
- [x] Claude Code, perquè et pot fer una eina que ho faci sola cada mes
- [ ] Un artifact
Explicació: Quan una transformació es repeteix igual, val la pena que Claude Code et construeixi una eina reutilitzable.
:::

:::quiz
P: Quin mode de permís és el més recomanable per començar?
- [x] Manual o Plan: et demana permís o et proposa un pla abans de fer res
- [ ] Bypass permissions
- [ ] Auto
Explicació: Mentre aprens, vols veure i aprovar cada pas. Els modes automàtics són per a qui ja hi té experiència.
:::

:::quiz
P: Quina carpeta has de donar a Claude Code?
- [ ] Tot el disc C:, així troba el que necessiti
- [x] Una carpeta concreta amb còpies dels fitxers que vols treballar
- [ ] La carpeta de l'empresa a la xarxa
Explicació: Com més acotada sigui la carpeta, més segur. I amb còpies, mai amb originals.
:::

:::quiz
P: Al portàtil de l'empresa, l'app et recomana instal·lar Git per a Windows. Què fas?
- [ ] L'instal·lo, és un programa conegut
- [x] Ho consulto amb IT, i mentrestant faig el mòdul al portàtil de casa
- [ ] Desactivo l'antivirus perquè no molesti
Explicació: Al portàtil corporatiu, instal·lar programes és decisió d'IT. El pla B és el portàtil de casa amb material fictici.
:::

## Victòria

Ja saps què és Claude Code, on és i quan te'l mereixes. Ets més enllà del 90% dels usuaris de Claude.

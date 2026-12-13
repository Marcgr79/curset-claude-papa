---
modul: M03
leccio: L01
titol: Compte personal, portàtil d'empresa — on és la línia
durada_min: 20
nivell: basic
objectius:
  - Entendre per què un compte personal no és una eina aprovada per l'empresa
  - Saber que el portàtil corporatiu pot estar monitorat i què implica
  - Trobar i llegir la política d'IA de la teva empresa
  - Preguntar-ho a IT i demanar un compte de Claude d'empresa
material: []
---

# Compte personal, portàtil d'empresa — on és la línia

:::perque
Una filtració de preus o de condicions d'un client pot costar un contracte, i saltar-se una política interna pot costar-te un disgust seriós. Això no és per espantar-te: és per fer servir Claude **amb tranquil·litat**, sabent que estàs fent les coses bé.
:::

## La diferència clau

Quan una empresa contracta una eina d'IA per a la plantilla (els anomenats plans **Team** o **Enterprise**, o altres eines corporatives), signa un **contracte** amb el proveïdor: on es guarden les dades, qui hi té accés, què passa si hi ha un problema. El departament d'informàtica i el de legal ho han revisat.

**El teu compte Pro personal no té res d'això.** És un contracte entre tu i Anthropic. L'empresa no l'ha revisat ni l'ha aprovat. Per tant:

- Tu ets responsable del que hi poses.
- La informació de l'empresa que hi enganxis surt dels sistemes de l'empresa.
- Si la teva empresa té una norma que diu "no posar dades internes en eines d'IA no aprovades", **la norma s'aplica també al teu compte personal**.

:::compte
Moltes grans empreses químiques tenen **acords de confidencialitat amb clients** (NDA) i polítiques de **seguretat de la informació**. Enganxar un contracte d'un client a una eina externa no aprovada pot incomplir-los, encara que la teva intenció sigui bona.
:::

## El teu cas: compte personal en un portàtil d'empresa

El portàtil és de l'empresa, i això té dues conseqüències que has de tenir molt presents:

**1. El portàtil pot estar monitorat.** Les grans empreses solen tenir programes de seguretat que poden registrar quines webs visites, quins fitxers puges a internet o quins programes instal·les (filtres web, antivirus corporatius o eines de *prevenció de pèrdua de dades*, DLP). No vol dir que algú et miri la pantalla, però **has de donar per fet que IT pot veure que fas servir Claude i què hi puges**. Per això:
- Treballa com si el teu cap pogués mirar per sobre l'espatlla. Si el que fas és correcte, no hi ha cap problema.
- **Mai** intentis amagar-ho ni saltar-te els bloquejos (VPN personals, navegadors alternatius, etc.).

**2. La política de l'empresa mana.** Si la norma diu "no es poden fer servir eines d'IA no aprovades amb informació de l'empresa", això **s'aplica encara que el compte sigui teu i el paguis tu**. I si la norma prohibeix directament fer servir IA externes al portàtil corporatiu, respecta-ho: fes el curs al mòbil o a un ordinador personal amb el material fictici, i fes servir Claude a la feina només quan l'empresa ho autoritzi.

:::compte
**Mai connectis el correu, el calendari, el OneDrive, el SharePoint ni el Teams de l'empresa al teu compte personal de Claude** (als mòduls 11 i 13 veuràs que Claude es pot connectar a aquestes eines). Això donaria a un compte personal accés a tota la informació de l'empresa. Només es pot fer si IT ho autoritza explícitament o amb un compte de Claude d'empresa.
:::

## Per què et convé demanar un compte d'empresa

Molts comercials no ho demanen per no molestar. Però és el millor escenari possible, per a tu i per a l'empresa. Claude té plans per a empreses (**Team** i **Enterprise**). Amb un compte d'empresa:

- **Pots fer servir dades reals de feina** (dins de la política interna): tarifes, contractes, Excels de vendes, sense haver-ho d'anonimitzar tot.
- **L'empresa ho controla**: IT gestiona els usuaris i l'accés (entres amb el compte corporatiu) i decideix quines connexions es permeten.
- **Les dades no s'usen per entrenar models per defecte**, segons la web oficial de preus (desembre 2026).
- **Es pot connectar legítimament** a l'Outlook, el calendari i els documents de l'empresa, si IT ho aprova.
- **No pagues tu**, i no corres el risc d'incomplir cap norma.

A més, ets el perfil ideal per demanar-ho: un comercial sènior que ha comprovat, amb material fictici, que l'eina estalvia hores. **Pots ser l'exemple que l'empresa necessita per fer el pas.**

## Què has de fer aquesta setmana

1. **Busca la política d'IA de la teva empresa.** Sovint està a la intranet, amb noms com "AI policy", "Use of generative AI", "Acceptable use", "Política d'ús d'IA generativa" o dins del codi de conducta.
2. **Mira si l'empresa ja té una eina d'IA aprovada** (per exemple, un Copilot o un Claude corporatiu). Si n'hi ha, **la informació confidencial va allà**, no al teu compte personal.
3. **Pregunta-ho a IT i al teu cap**, encara que hagis trobat la política: confirmaràs que fas les coses bé i obriràs la porta a un compte d'empresa. Pots fer servir aquest prompt per preparar el mail:

:::prompt
Escriu un mail breu i professional per al departament d'informàtica, amb còpia al meu responsable. Context: soc comercial sènior i estic aprenent a fer servir Claude (d'Anthropic) amb un compte personal, des del portàtil de l'empresa, només amb material fictici o públic. Vull preguntar: 1) si la política de l'empresa permet fer servir una eina d'IA externa al portàtil corporatiu, i per a quines tasques (mails genèrics, traduccions, presentacions amb dades públiques), 2) quina informació no s'hi pot posar mai, 3) si l'empresa té o preveu una eina d'IA corporativa, i 4) si seria possible tenir un compte de Claude d'empresa (plans Team o Enterprise), perquè ja he comprovat que m'estalvia temps en mails, anàlisi d'Excels i preparació de visites, i m'agradaria fer-lo servir amb dades reals de manera segura i autoritzada. To col·laboratiu i positiu. Màxim 15 línies. En castellà.
:::

:::exercici
La teva fitxa de política (10 minuts):

1. Busca la política d'IA a la intranet o el codi de conducta. Si la trobes, llegeix-la.
2. Si és llarga, **no l'enganxis sencera a Claude si és un document intern confidencial**. Llegeix-la tu i apunta les regles clau. (Si és un document públic, sí que pots demanar a Claude que te la resumeixi.)
3. Apunta en un paper o al mòbil, en 4 línies:
   - Què **no** es pot posar mai en eines d'IA externes.
   - Si es pot fer servir una IA externa al portàtil corporatiu.
   - Si hi ha una eina aprovada i quina.
   - A qui preguntar en cas de dubte.
4. Prepara el mail per a IT amb el prompt d'aquí dalt, revisa'l i **envia'l tu** des del teu correu de feina.
5. Mentre no tinguis resposta, aplica la regla d'or d'aquí sota.
:::

:::consell
**Regla d'or mentre no tinguis resposta:** fes servir Claude per a tot allò on la informació sigui **teva, pública o anonimitzada**. Ja veuràs que és la gran majoria de la feina.
:::

:::quiz
P: La política de la teva empresa diu que no es poden posar dades internes en eines d'IA no aprovades. S'aplica al teu compte personal de Claude?
- [x] Sí, la política s'aplica a la informació de l'empresa, sigui on sigui
- [ ] No, perquè el compte el pago jo
- [ ] Només si ho faig des del portàtil de l'empresa
Explicació: El que compta és de qui és la informació, no qui paga l'eina.
:::

:::quiz
P: L'empresa té una eina d'IA corporativa aprovada. On analitzes un contracte confidencial d'un client?
- [ ] Al teu compte personal de Claude, que és millor
- [x] A l'eina corporativa aprovada
- [ ] Enlloc, la IA no serveix per a contractes
Explicació: La informació confidencial va a les eines que l'empresa ha aprovat i protegeix amb contracte.
:::


:::quiz
P: Fas servir Claude al portàtil de l'empresa amb el teu compte personal. Què has de donar per fet?
- [ ] Que ningú ho pot veure, perquè el compte és meu
- [x] Que IT pot veure quines webs visito i què hi pujo, i que la política de l'empresa s'aplica
- [ ] Que si faig servir el mode d'incògnit del navegador ningú ho sabrà
Explicació: Els portàtils corporatius solen tenir eines de seguretat que registren l'activitat. Treballa sempre com si ho pogués veure el teu cap.
:::

:::quiz
P: Vols que Claude et prepari el brief del dilluns amb els teus mails i el teu calendari de feina. Pots connectar l'Outlook corporatiu al teu compte personal?
- [ ] Sí, és la meva bústia
- [x] No, només amb autorització explícita d'IT o amb un compte de Claude d'empresa
Explicació: Connectar-lo donaria a un compte personal accés a tota la informació de l'empresa.
:::

:::quiz
P: Quin és el principal avantatge per a tu d'un compte de Claude d'empresa?
- [ ] Que és més barat
- [x] Que pots fer servir dades reals de feina dins de la política, amb el control i la protecció de l'empresa
- [ ] Que té models diferents
Explicació: Amb un compte d'empresa, la informació de feina es queda en una eina aprovada i controlada per IT.
:::

## Victòria

Ja saps on és la línia i què has de preguntar. Això et protegeix a tu i a la teva empresa. **Marca la lliçó com a feta.**

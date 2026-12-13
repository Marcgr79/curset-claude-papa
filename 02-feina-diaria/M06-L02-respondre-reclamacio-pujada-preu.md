---
modul: M06
leccio: L02
titol: Respondre una reclamació per pujada de preu
durada_min: 15
nivell: basic
objectius:
  - Analitzar el que realment demana un client enfadat
  - Preparar 2–3 respostes amb estratègies diferents
  - Mantenir la posició de preu sense trencar la relació
material: [05-material-practica/mails/reclamacio-pujada-preu.txt]
---

# Respondre una reclamació per pujada de preu

:::perque
Un client que es queixa d'una pujada et pot fer perdre una tarda: rellegir, pensar com respondre, no voler semblar arrogant ni fluix. Claude no negocia per tu, però és un company excel·lent per **pensar en fred**: què hi ha darrere la queixa, quines opcions tens i com dir-ho. Tu continues decidint fins on cedeixes.
:::

## El cas

El 16 de novembre vas enviar a Polimers Iberia SL les tarifes 2027: el plastificant **Valltex DOTP passa d'1,62 a 1,75 €/kg (+8%)**. L'Ana Ruiz, cap de Compres, t'ha contestat molt molesta: és el tercer any de pujades, el seu client d'automoció els ha congelat preus, al setembre van patir dos retards d'entrega sense avís, i té una oferta d'un altre proveïdor a **1,66 €/kg**. Si no hi ha "un gest important", mourà la meitat del volum. Vol resposta abans del comitè de compres.

Tens el fil sencer al fitxer `reclamacio-pujada-preu.txt`. Al final hi ha una **nota interna** amb el que tu saps i el client no: el teu cost, el marge, i fins on t'autoritza a baixar la Montse, la teva directora comercial.

## Pas 1 — Entendre abans de respondre

El primer error amb un mail enfadat és respondre de seguida. Primer, demana a Claude que t'ajudi a llegir-lo.

Obre el fitxer (doble clic, s'obre amb el Bloc de notes), selecciona-ho tot (**Ctrl+A**), copia-ho (**Ctrl+C**) i enganxa-ho a sota d'aquest prompt. També pots arrossegar el fitxer directament a la caixa de Claude o clicar el botó **+** per adjuntar-lo `[CAPTURA: botó + de la caixa de text amb l'opció d'adjuntar fitxers]`.

:::prompt
Soc el Key Account Manager de Químiques del Vallès. T'enganxo un fil de mails amb una clienta que es queixa de la nostra pujada de preus de 2027, i al final una nota interna meva. Abans de redactar res, analitza-ho:

1. Què demana exactament i què crec que necessita de veritat (pot ser diferent).
2. Quin risc real veus: perdre el client, perdre la meitat del volum, o pressió de negociació.
3. Quins arguments fa servir, quins són sòlids (per exemple, els retards) i quins són més febles.
4. Quin marge de maniobra tinc segons la nota interna.

Sigues directe, en punts curts.
:::

Llegeix l'anàlisi amb ulls de comercial veterà. Hi estàs d'acord? Si no, digues-li: "No, l'Ana no és de les que marxen; ho fa cada any per pressionar". **El teu coneixement del client val més que l'anàlisi de Claude.**

:::compte
Fixa't en la **nota interna**: cost, marge, preu mínim autoritzat. En aquest exercici és fictícia i la pots enganxar. **A la vida real, aquesta és exactament la informació que no has de posar al teu compte personal** (M3). Fes-ho amb percentatges o números indexats ("el meu marge és baix, puc baixar com a màxim un 3% si signen 12 mesos") i amb noms inventats. Claude raona igual de bé.
:::

## Pas 2 — Tres estratègies, tres esborranys

:::prompt
Ara prepara'm 3 esborranys de resposta a l'Ana, cadascun amb una estratègia diferent:

A) Mantenir l'1,75 €/kg, explicant bé els motius (energia i matèries primeres) i, sobretot, donant una resposta seriosa als retards: què va passar i què hem canviat (estoc de seguretat de 60 t per a clients clau).
B) Baixar a 1,70 €/kg (+5%) només si signem un acord de 12 mesos amb un mínim de 400 tones/any, més l'estoc de seguretat.
C) Esglaonar: 1,70 €/kg de gener a juny i 1,75 €/kg a partir de juliol, a canvi del mateix acord de volum.

Per a cada una: un mail en català de màxim 12 línies, to respectuós i ferm, sense disculpar-nos per pujar (sí pels retards). Que respongui els 3 punts que ella demana al seu últim mail. A sota de cada esborrany, en una línia, digues-me el principal risc d'aquella estratègia.
:::

:::consell
Demanar **opcions** en lloc d'una sola resposta és un dels millors trucs. Veure tres camins posats sobre la taula t'ajuda a decidir, i sovint acabes combinant-ne dos.
:::

## Pas 3 — Polir el triat

Tria'n un i acaba'l. Exemples del que pots demanar:

:::prompt
M'agrada la B, però no diguis encara la xifra d'1,70: proposa-li una reunió dijous amb la Montse per presentar-li l'acord de 12 mesos, i deixa entreveure que hi ha marge si hi ha compromís de volum. I que soni menys a carta oficial: l'Ana i jo ens coneixem fa anys.
:::

:::compte
Qualsevol concessió (preu, terminis, estoc) l'has d'haver pactat abans internament. Claude només sap el que li expliques: no coneix la política de l'empresa ni el que la Montse et deixaria fer en un cas diferent.
:::

:::exercici
**Practica amb el fil complet** (10 minuts)

1. Obre `05-material-practica/mails/reclamacio-pujada-preu.txt` i enganxa'l a Claude amb el prompt del pas 1.
2. Llegeix l'anàlisi i **corregeix-la** almenys en un punt amb el teu criteri de comercial.
3. Demana les 3 estratègies (pas 2).
4. Tria'n una, demana dues millores i deixa el mail final llest.
5. Bonus: demana a Claude "Ara fes de l'Ana: com respondria ella a aquest mail?" i prepara't la contrarèplica. (Al M8-L04 farem un assaig complet d'aquesta negociació.)
:::

## Mini-test

:::quiz
P: Quin és el primer pas davant d'un mail de reclamació?
- [ ] Demanar directament "respon aquest mail"
- [x] Demanar a Claude que analitzi què demana el client i què necessita de veritat
- [ ] Reenviar-lo a la directora comercial
Explicació: Entendre la reclamació abans de respondre evita mails precipitats. L'anàlisi també t'ajuda a decidir l'estratègia.
:::

:::quiz
P: L'anàlisi de Claude diu que hi ha risc alt de perdre el client, però tu saps que la clienta fa el mateix cada any. Què fas?
- [ ] Faig cas a Claude, que ha llegit el mail amb atenció
- [x] Li dic a Claude el que sé del client i li demano que ho tingui en compte
- [ ] Deixo de fer servir Claude per a reclamacions
Explicació: Claude només sap el que hi ha al mail. El teu coneixement de la relació és informació clau: dona-li i la resposta serà molt millor.
:::

:::quiz
P: A la vida real, quina d'aquestes dades NO hauries d'enganxar tal qual al teu compte personal de Claude?
- [ ] El to del mail i el tipus de queixa
- [ ] Que la pujada és d'un 8% per energia i matèries primeres
- [x] La nota interna amb el teu cost, el teu marge i el preu mínim autoritzat
Explicació: Costos, marges i límits de negociació són informació molt confidencial. Pots treballar amb percentatges i noms inventats, i posar les dades reals al final.
:::

## Victòria

Has transformat un mail que et feia pujar la pressió en tres opcions pensades i una resposta ferma i cordial. I has fet servir Claude com a sparring de negociació, no només com a redactor.

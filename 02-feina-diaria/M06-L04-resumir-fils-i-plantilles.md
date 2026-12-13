---
modul: M06
leccio: L04
titol: Resumir fils llargs i crear les teves plantilles
durada_min: 15
nivell: basic
objectius:
  - Resumir un fil llarg en anglès en 30 segons, amb accions i responsables
  - Detectar promeses incomplertes abans de trucar al client
  - Desar plantilles de mails habituals al teu Projecte
material: [05-material-practica/mails/fil-llarg-angles-per-resumir.txt]
---

# Resumir fils llargs i crear les teves plantilles

:::perque
Tornes d'un viatge i tens un fil de 10 mails en anglès entre el client, qualitat, logística i tu mateix, que comença amb un retard i acaba amb la renovació del contracte. Abans de trucar al client has de saber què ha passat, qui ha promès què i què queda pendent. Llegir-ho et costa mitja hora; Claude t'ho resumeix en català en 30 segons.
:::

## El cas

Nordhavn Plastics A/S (Dinamarca) és un client important de Valltex DOTP. Des del setembre, el fil amb en **Lars Thygesen**, Procurement Manager, ho té tot: un camió que no arriba, un lot amb el color fora d'especificació, un informe 8D, una compensació de 7.820 €, una reunió a Aarhus i la negociació del contracte 2027. L'últim mail és del 3 de desembre i diu que, si us poseu d'acord en el preu, poden signar abans del 18 de desembre.

El fil és a `fil-llarg-angles-per-resumir.txt`.

## Pas 1 — El resum que necessites abans de trucar

Obre el fitxer, copia-ho tot i enganxa-ho a sota d'aquest prompt (o adjunta el fitxer amb el botó **+**):

:::prompt
T'enganxo un fil de mails en anglès amb un client. Soc el Key Account Manager i he de trucar-li d'aquí a 10 minuts. Dona'm, en català:

1. Resum en 3 línies: què ha passat i en quin punt som ara.
2. Què demana el client ara mateix.
3. Compromisos que hem pres nosaltres, qui els va prendre i quan, i si s'han complert.
4. Coses pendents i de qui depenen, amb les dates límit.
5. Qualsevol promesa nostra que no s'hagi complert o qualsevol contradicció entre el que vam dir i el que ha passat.

En punts curts.
:::

El punt 5 és el que et pot salvar la trucada. En aquest fil hi ha una promesa que vas fer tu mateix i que no s'ha complert. Si el client te la recorda abans que tu la mencionis, comences la trucada perdent.

## Pas 2 — La cronologia i la resposta

:::prompt
Ara fes-me una cronologia en forma de taula: data, qui, què va dir o fer, en una línia per mail.

Després, esborrany de resposta a l'últim mail d'en Lars, en anglès: reconeix el problema de l'abonament i digues que ho estic comprovant amb finances avui mateix; sobre el preu, mantenim l'1,71 €/kg però acceptem l'opció de +20% de volum; i dona una data concreta per a la FDS en danès (deixa-la entre claudàtors perquè la confirmi). Màxim 10 línies. A sota, traducció al català.
:::

Si la incidència acaba en una reclamació formal, la cronologia és la base de l'informe.

:::consell
Ho pots fer també **des del mòbil**: reenvia't el fil, copia'l a l'app de Claude i demana el resum mentre esperes a la porta d'embarcament (M4).
:::

## Pas 3 — Les teves plantilles

Hi ha mails que escrius cada setmana: confirmació de comanda amb retard, enviament de fitxes de seguretat, seguiment d'oferta sense resposta, demanda de previsió de consum trimestral. En lloc de redactar-los cada vegada, prepara una plantilla i desa-la al Projecte.

:::prompt
Ajuda'm a crear 4 plantilles de mail que faig servir sovint com a comercial de químiques:

1. Enviament de fitxa tècnica i fitxa de dades de seguretat (FDS) d'un producte.
2. Seguiment d'una oferta enviada fa 10 dies sense resposta (amable, sense pressionar).
3. Petició de previsió de consum per al trimestre següent.
4. Avís de retard d'entrega amb nova data.

Per a cada una: versió en castellà i en anglès, màxim 6 línies, amb camps entre claudàtors [CLIENT], [PRODUCTE], [DATA]. Fes-les sonar naturals, no de robot.
:::

Ara desa-les al teu Projecte "La meva feina" (M5):

1. Demana a Claude: "Posa les 4 plantilles en un sol document de text".
2. Descarrega el document.
3. Obre el Projecte, ves a la secció de fitxers o coneixement i puja-hi el document `[CAPTURA: secció de fitxers del Projecte amb el botó per afegir contingut]`.

A partir d'aquí, dins el Projecte n'hi ha prou amb escriure: "Plantilla 2 per a Cosmètica Pirineu, oferta de propilenglicol del dia 3" i tens el mail fet.

:::compte
**Connectar Claude al teu correu.** Claude es pot connectar a un compte d'Outlook.com/Hotmail **personal** (connector Microsoft 365) i existeix un complement de Claude per a Outlook. Però el correu de l'empresa és corporatiu: connectar-lo a un compte personal de Claude normalment **no està permès** i, a més, ho ha d'activar l'administrador de sistemes de l'empresa. Consulta-ho amb informàtica abans de provar-ho. Mentrestant, copiar i enganxar (anonimitzant) funciona perfectament. Ho veurem amb més calma al M11.
:::

:::exercici
**Resum + plantilla** (10 minuts)

1. Fes el resum del pas 1 amb el fitxer `fil-llarg-angles-per-resumir.txt`.
2. Busca tu la promesa incomplerta (pista: mira el que vas escriure el 9 de novembre i el que diu en Lars el 3 de desembre). L'ha trobat Claude?
3. Demana la cronologia i l'esborrany de resposta del pas 2.
4. Crea les plantilles del pas 3, però canvia-les per les **4 que tu escrius més sovint**.
5. Puja-les al teu Projecte i prova-ne una: "Fes servir la plantilla de seguiment d'oferta per a Farmabase Centro".
:::

## Mini-test

:::quiz
P: Per què és útil demanar "promeses no complertes o contradiccions" en el resum d'un fil?
- [ ] Per saber a qui culpar
- [x] Per no ser sorprès pel client i poder treure el tema tu primer
- [ ] Perquè Claude ho fa sempre sense demanar-ho
Explicació: En els fils llargs, el perill és oblidar una cosa que vam prometre. Saber-ho abans de trucar et permet anticipar-te i quedar bé.
:::

:::quiz
P: On és millor desar les teves plantilles de mail?
- [ ] En una conversa qualsevol de Claude
- [x] Com a document del teu Projecte
- [ ] No cal desar-les, Claude se'n recordarà sempre
Explicació: Els documents del Projecte estan disponibles a totes les converses d'aquell Projecte. Així només has de dir "plantilla 2 per a...".
:::

:::quiz
P: Vols connectar Claude al correu de l'empresa. Què has de fer primer?
- [ ] Res, és una opció més de Claude
- [x] Consultar-ho amb informàtica, perquè és un compte corporatiu i el teu Claude és personal
- [ ] Fer servir la contrasenya de l'empresa al teu compte personal
Explicació: Connectar el correu corporatiu requereix l'administrador i pot anar contra la política de l'empresa. Mentrestant, copiar i enganxar sense dades sensibles és segur.
:::

## Victòria

Pots posar-te al dia d'un fil de 10 mails en anglès en 30 segons, saps què has de solucionar abans que t'ho retreguin i tens les teves respostes habituals a un clic. Has acabat el mòdul de mails: és la feina on més temps estalviaràs cada setmana.

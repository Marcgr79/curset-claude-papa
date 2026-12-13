---
modul: M06
leccio: L03
titol: Anunciar una pujada de preus (la carta anual)
durada_min: 15
nivell: intermedi
objectius:
  - Escriure la carta de preus anual amb arguments sòlids
  - Adaptar el mateix missatge a tres tipus de client
  - Preparar les respostes a les objeccions més previsibles
material: []
---

# Anunciar una pujada de preus (la carta anual)

:::perque
Cada tardor toca el mateix: comunicar la pujada de preus de l'any següent a 40 clients, cadascun amb la seva sensibilitat. Una carta mal plantejada genera 15 mails de queixa; una de ben plantejada, tres. Amb Claude prepares la base en 5 minuts i l'adaptes a cada perfil en segons.
:::

## Pas 1 — Dona-li el context que tu ja saps

La qualitat de la carta depèn dels motius que li expliquis. Claude no coneix els teus costos: tu sí. Prova:

:::prompt
Ajuda'm a redactar la carta de comunicació de preus per al 2027 de Químiques del Vallès SA.

Context:
- Pugem entre un 6% i un 9% segons la família de producte, a partir de l'1 de gener de 2027 (per exemple, Vallacryl E-45 +7,5% i Valltex DOTP +8%).
- Motius: l'energia (gas i electricitat) ha pujat de manera sostinguda durant el 2026, igual que diverses matèries primeres, una part de les quals comprem en dòlars; el transport per carretera també ha pujat; i hem invertit en reduir emissions al nostre centre de Granollers.
- Hem absorbit nosaltres una part de l'increment durant el 2026 sense repercutir-lo.
- Mantenim terminis d'entrega i servei tècnic.

Vull una carta de màxim 15 línies, en castellà, to professional i transparent, sense dramatitzar ni disculpar-se. Que acabi oferint una reunió per revisar l'acord anual. Deixa entre claudàtors els camps que he d'omplir per a cada client: [NOM], [PRODUCTE], [% PUJADA].
:::

:::consell
Fixa't que el prompt diu **"sense disculpar-se"**. Si no ho dius, Claude tendeix a ser massa amable ("lamentem profundament..."). En una carta de preus, la disculpa debilita la posició.
:::

## Pas 2 — Tres clients, tres versions

No és el mateix un distribuïdor que compra per preu que un client industrial que valora la seguretat de subministrament. Demana-li les variants:

:::prompt
Ara adapta la carta a tres perfils de client. Mantingues els fets i les xifres; canvia l'èmfasi:

1. Client molt sensible al preu, que té ofertes de la competència (com Polimers Iberia, transformador de plàstics per a automoció): èmfasi en que la pujada és de mercat, en la fiabilitat d'entrega i en la qualitat constant.
2. Client industrial que creix amb nosaltres i no es pot permetre aturar la línia (com Pintures Mediterrània, fabricant de pintures): èmfasi en la seguretat de subministrament i en el suport tècnic.
3. Client del nord d'Europa, formal i que valora la sostenibilitat (com Nordhavn Plastics, a Dinamarca): en anglès, èmfasi en la inversió en reducció d'emissions i en el compliment REACH. Afegeix a sota la traducció al català.
:::

## Pas 3 — Prepara't per a les respostes

La carta és només el primer moviment. Anticipa les objeccions:

:::prompt
Fes una taula amb les 6 objeccions més probables que rebré dels clients després d'aquesta carta (per exemple "la competència no puja", "els preus del gas ja estan baixant", "us demano congelar el preu"). Per a cada una: una resposta curta i sòlida que pugui fer servir en un mail o per telèfon, i una pregunta que jo li pugui tornar al client.
:::

Aquesta taula val or: imprimeix-la o desa-la al teu Projecte (M5) com a document de coneixement. Quan arribi una objecció, ja tens la resposta pensada.

:::compte
Si escrius a la carta que "l'energia ens ha pujat un 25%", ha de ser cert i defensable. Claude **no comprova** les xifres que li dones i, si li demanes dades de mercat sense fonts, se les pot inventar (al·lucinació). Fes servir les xifres del teu departament de pricing o, al M9, aprendràs a buscar-les amb fonts verificables.
:::

:::exercici
**Prepara el teu "kit de pujada de preus"** (10 minuts)

1. Escriu el prompt del pas 1 amb els motius **reals** (en percentatges, sense dades confidencials) de la teva darrera pujada o de la propera.
2. Demana les tres variants del pas 2. Canvia els perfils per tres clients teus reals (amb noms inventats).
3. Fes la taula d'objeccions del pas 3.
4. Desa'ho tot en un document: demana a Claude "Posa la carta base, les tres variants i la taula d'objeccions en un document Word que pugui descarregar". Clica el fitxer que et genera per descarregar-lo `[CAPTURA: fitxer Word generat dins la conversa amb el botó de descàrrega]`.
:::

## Mini-test

:::quiz
P: Per què és important explicar a Claude els motius reals de la pujada?
- [x] Perquè Claude no coneix els teus costos i sense motius concrets la carta serà genèrica
- [ ] Perquè Claude els comprovarà a internet
- [ ] No cal, Claude ja sap per què pugen els preus a la química
Explicació: La força d'una carta de preus són els arguments concrets. Claude redacta, però els fets els aportes tu.
:::

:::quiz
P: Vols que la carta soni segura i no submisa. Què afegeixes al prompt?
- [ ] "Fes-la molt amable"
- [x] "To professional i transparent, sense disculpar-se"
- [ ] Res, ja ho farà bé
Explicació: Si no li dius el to, Claude tendeix a suavitzar massa. Dir explícitament "sense disculpar-se" canvia molt el resultat.
:::

:::quiz
P: Claude t'escriu a la carta "els preus de l'energia han pujat un 40% a Europa" sense que tu li hagis donat aquesta xifra. Què fas?
- [ ] La deixo, sona convincent
- [x] La trec o la verifico amb una font fiable abans d'enviar
- [ ] La canvio per un 30% per ser prudent
Explicació: Una xifra que no has donat tu pot ser inventada. En una carta comercial, una dada falsa et pot fer perdre credibilitat davant el client.
:::

## Victòria

Tens un kit complet: carta base, tres variants per perfil de client i les respostes a les objeccions. La propera campanya de preus et costarà una hora en lloc d'una setmana.

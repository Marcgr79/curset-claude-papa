---
modul: M10
leccio: L04
titol: Comparador d'ofertes
durada_min: 18
nivell: intermedi
objectius:
  - Crear un comparador de fins a 3 ofertes amb criteris econòmics i no econòmics
  - Veure el cost real per al client i el marge real per a tu
  - Preparar arguments per a la negociació a partir de la comparació
material: []
---

# Comparador d'ofertes

:::perque
A la negociació anual de contracte, el client sovint compara la teva oferta amb la d'un competidor: "ells em donen 2 cèntims menys". Però el preu per kg no ho és tot: termini de pagament, Incoterm, comanda mínima, termini d'entrega. Aquest comparador posa les ofertes una al costat de l'altra i et diu quina és realment més barata, i quins arguments tens.
:::

## Pas 1 — Crea el comparador (5 minuts)

:::prompt
Crea'm un artifact interactiu en català: un comparador de fins a 3 ofertes de subministrament d'un producte químic, des del punt de vista del client.

Per a cada oferta (columnes A, B i C, amb un nom editable), camps editables:
- Proveïdor (text) i producte
- Preu €/kg
- Incoterm (EXW, FCA, DAP, DDP) i cost de transport estimat €/kg si el client l'ha de pagar
- Termini de pagament (dies)
- Comanda mínima (tones) i termini d'entrega (dies)
- Descompte per volum: % a partir de X tones anuals
- Puntuació de 1 a 5 de: qualitat/consistència, servei tècnic, seguretat de subministrament, sostenibilitat (certificats, petjada de CO2)

Camps generals: volum anual previst (tones) i cost de finançament del client (% anual, per defecte 5 %).

Resultats:
- Cost total anual per al client de cada oferta (preu + transport − descompte, i ajustat pel valor financer del termini de pagament)
- Diferència en € i en % respecte a l'oferta més barata
- Una puntuació global ponderada (70 % cost, 30 % criteris qualitatius; ponderació editable)
- Un gràfic de barres comparant el cost total i un gràfic de radar amb els criteris qualitatius
- Un requadre "Arguments" que generi automàticament frases del tipus "L'oferta B és 0,02 €/kg més cara, però amb 30 dies més de pagament la diferència real és de X €/any".

Valors d'exemple per poder-ho provar:
- A (nosaltres, Químiques del Vallès): 1,62 €/kg, DAP, 60 dies, mínim 10 t, 7 dies, 2 % a partir de 200 t, qualitat 5, servei 5, seguretat 4, sostenibilitat 4
- B (competidor asiàtic): 1,54 €/kg, FCA, transport 0,06 €/kg, 30 dies, mínim 20 t, 45 dies, sense descompte, qualitat 3, servei 2, seguretat 3, sostenibilitat 2
- C (distribuïdor local): 1,66 €/kg, DDP, 90 dies, mínim 2 t, 3 dies, 1 % a partir de 100 t, qualitat 4, servei 4, seguretat 4, sostenibilitat 3
- Volum anual: 240 tones
:::

[CAPTURA: comparador amb 3 columnes, gràfic de barres de cost total i requadre d'arguments]

## Pas 2 — Llegeix el resultat com a comercial (5 minuts)

Mira el requadre "Arguments". Amb els valors d'exemple, l'oferta B sembla la més barata pel preu, però té transport a part, menys dies de pagament i 45 dies d'entrega. Pregunta't:
- Quant val realment la diferència a l'any?
- Quin risc té el client si el vaixell arriba tard?

Amb els valors d'exemple, el comparador t'hauria de dir, aproximadament, que el cost total anual és d'uns **378.000 €** amb l'oferta A, uns **382.000 €** amb la B i uns **390.000 €** amb la C. **L'oferta A és la més barata en cost total**, encara que la B tingui el preu per kg més baix: el descompte per volum, el transport inclòs i els 30 dies més de pagament ho giren. Si les teves xifres són una mica diferents, pregunta a Claude com calcula el cost financer: hi ha més d'una manera raonable de fer-ho.

:::consell
Demana a Claude: **"A partir del comparador, escriu-me 5 arguments per defensar l'oferta A davant del comprador, sense criticar directament el competidor, i les 3 objeccions més probables amb una resposta per a cadascuna."** Tens la preparació de la reunió feta.
:::

:::compte
Les ofertes de competidors que t'ensenya un client són informació delicada. Al comparador fes servir noms genèrics ("Competidor B") i números arrodonits. I recorda: els càlculs de cost financer són aproximats; serveixen per argumentar, no per fer un contracte.
:::

:::exercici
1. Crea el comparador amb el prompt.
2. Quina oferta té el cost total anual més baix? Coincideix amb la que té el preu per kg més baix?
3. Canvia el termini de pagament de l'oferta A de 60 a 90 dies. Quant baixa el cost per al client? (Hauria de ser uns 1.500 € l'any.)
4. Juga amb la ponderació: si el client només mira el preu (100 % cost), qui guanya? I amb 60/40?
5. Demana els 5 arguments i les 3 objeccions del consell i guarda'ls per al mòdul de presentacions o mails.
:::

:::quiz
P: Per què el termini de pagament afecta el cost real d'una oferta?
- [x] Perquè pagar més tard permet al client tenir els diners més temps, i això té un valor financer
- [ ] Perquè els proveïdors que cobren més tard sempre són més cars
- [ ] No l'afecta, només compta el preu per kg
Explicació: 30 dies més de pagament sobre 240 tones és un estalvi financer real per al client, i és un argument de venda.
:::

:::quiz
P: En aquest comparador, què passa si poses la ponderació a 100 % cost?
- [ ] El gràfic de radar desapareix
- [x] La qualitat, el servei i la sostenibilitat deixen de comptar a la puntuació global
- [ ] El comparador deixa de funcionar
Explicació: La ponderació et deixa veure la decisió amb els ulls de diferents compradors: el que només mira el preu i el que valora el servei.
:::

:::quiz
P: Un client t'ensenya l'oferta d'un competidor. Com la poses al comparador?
- [ ] Amb el nom del competidor i el preu exacte, i la comparteixo amb l'equip
- [x] Amb un nom genèric i números arrodonits, i em quedo l'eina per a mi
- [ ] No la poso; el comparador només serveix per a les meves ofertes
Explicació: Fa la mateixa feina amb dades menys sensibles. Protegeixes el client i la teva empresa.
:::

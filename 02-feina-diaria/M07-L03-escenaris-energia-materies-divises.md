---
modul: M07
leccio: L03
titol: "Escenaris: energia, matèries primeres i divises"
durada_min: 20
nivell: intermedi
objectius:
  - Simular l'impacte d'una pujada d'energia sobre el marge
  - Calcular l'efecte del canvi euro/dòlar en una matèria primera comprada en dòlars
  - Fer servir i entendre un Excel d'escenaris (optimista, base, pessimista)
material: [05-material-practica/excels/llista-preus-costos-2026.xlsx, 05-material-practica/excels/escenaris-costos-2027.xlsx]
---

# Escenaris: energia, matèries primeres i divises

:::perque
"Si el gas puja un 25%, quant hem de pujar el preu?" "Si l'euro cau a la paritat amb el dòlar, on quedem?" Són les preguntes que et farà la teva directora i les que t'ajuden a defensar una pujada davant el client. Amb Claude, cada escenari és una frase, i al final tens una taula clara per a la reunió.
:::

## El punt de partida

Seguim amb el **Vallacryl E-45** (dades a `llista-preus-costos-2026.xlsx`):

| Concepte | €/kg |
|---|---|
| Preu de tarifa 2026 | 1,89 |
| Matèria primera | 1,12 |
| Energia | 0,22 |
| Logística | 0,08 |
| Altres costos | 0,09 |
| **Cost total** | **1,51** |
| **Marge** | **0,38 (20,1%)** |

La **meitat** de la matèria primera es paga en dòlars. Amb el canvi de referència de 2026 (1 € = 1,12 $), aquesta meitat són 0,56 €/kg.

## Escenari 1 — Puja l'energia

Puja l'Excel de preus i escriu:

:::prompt
Per al Vallacryl E-45: si el cost d'energia puja un 25% i la resta de costos es queden igual, quin marge em queda en €/kg i en %? Quant hauria de pujar el preu de tarifa, en € i en %, per mantenir el mateix marge en % que tinc ara? Mostra els càlculs pas a pas.
:::

Comprova-ho: l'energia passa de 0,22 a 0,275 €/kg, el marge baixa al **17,2%**, i per recuperar el 20,1% el preu hauria de pujar fins a uns **1,96 €/kg (+3,6%)**.

:::consell
Fixa't en el resultat: un 25% més d'energia només obliga a pujar un 3,6% el preu, perquè l'energia és una part petita del cost. Aquest és un argument potentíssim per a una carta de preus (M6-L03): "repercutim només l'impacte real".
:::

## Escenari 2 — Cau l'euro

:::prompt
Ara un altre escenari, amb l'energia com al principi. La meitat de la matèria primera del Vallacryl E-45 (0,56 €/kg) la paguem en dòlars amb un canvi d'1,12 $/€. Si el canvi passa a 1,00, quant em costa aquesta part en €/kg i quin marge em queda? I si passa a 1,20?
:::

Comprova-ho: a 1,00 la part en dòlars et costa uns 0,63 €/kg (7 cèntims més), el cost total puja a 1,58 €/kg i el marge cau al **16,6%**. Un moviment de divises fa més mal que la pujada d'energia de l'escenari 1! A 1,20, en canvi, el marge pujaria al 22%.

## Escenari 3 — Un Excel d'escenaris complet

El departament financer t'ha passat `escenaris-costos-2027.xlsx`: un full amb supòsits optimista, base i pessimista (energia, matèries primeres, euro/dòlar, logística) i l'impacte en els 30 productes. Puja'l:

:::prompt
Explica'm aquest Excel com si fos el meu primer dia: què calcula cada full, quines cel·les puc canviar i com es tria l'escenari. Després respon:
1. En l'escenari pessimista, quins 5 productes necessiten més pujada de preu per mantenir el marge de 2026?
2. En quins productes la pujada de tarifa proposada per al 2027 NO és suficient en l'escenari base?
3. Quin pes té el canvi euro/dòlar en aquests resultats? Quins productes són més sensibles al dòlar?
:::

:::consell
Pots demanar-li que et torni el mateix Excel amb una pestanya nova: "Afegeix-hi una pestanya amb una taula 3×3 per al Vallacryl E-45 combinant energia (igual, +15%, +25%) i canvi (1,20 / 1,12 / 1,00), amb el marge en cada cas i en vermell si baixa del 15%. Amb fórmules." Descarrega'l i comprova que, si canvies un supòsit, la taula es recalcula `[CAPTURA: taula d'escenaris 3x3 a Excel amb caselles vermelles]`.
:::

:::compte
**Claude no et diu cap a on anirà el gas ni l'euro.** Calcula el que passaria *si* passés. Si li demanes "on serà el dòlar a l'estiu", et pot donar una opinió que sembla molt segura però que ningú pot saber. Per a previsions, fes servir les dades del teu departament financer o fonts oficials (M9), i fes servir Claude per fer els números de cada hipòtesi.
:::

:::exercici
**El teu quadre d'escenaris** (15 minuts)

1. Fes l'escenari 1 i comprova que el marge baixa al 17,2%.
2. Fes l'escenari 2 i comprova el 16,6% a 1,00 $/€.
3. Fes l'escenari 3 amb `escenaris-costos-2027.xlsx`. Canvia a l'Excel l'escenari triat (cel·la desplegable del full "Supòsits") i comprova que Claude t'ha explicat bé com funciona.
4. Demana la pestanya 3×3 del consell i comprova que es recalcula.
5. Acaba amb aquest prompt: "Resumeix en 4 frases per a la meva directora quins productes són més vulnerables a l'energia i quins al dòlar, i quina recomanació de preus faries per al 2027".
:::

## Mini-test

:::quiz
P: L'energia és un 14% del cost d'un producte i puja un 25%. Quant puja aproximadament el cost total?
- [ ] Un 25%
- [x] Al voltant d'un 3,5%
- [ ] Un 14%
Explicació: Només puja la part d'energia: 25% × 14% ≈ 3,5% del cost total. Per això l'impacte en el preu és molt menor del que sembla.
:::

:::quiz
P: Compres una matèria primera en dòlars. Si l'euro passa d'1,12 a 1,00 dòlars, què passa amb el teu cost en euros?
- [ ] Baixa, perquè l'euro val menys
- [x] Puja, perquè necessites més euros per pagar els mateixos dòlars
- [ ] No canvia
Explicació: Amb un euro més feble, cada dòlar et costa més euros. El que abans pagaves amb 0,56 € ara et costa uns 0,63 €.
:::

:::quiz
P: Per a què NO hauries de fer servir Claude en aquesta lliçó?
- [ ] Per calcular el marge si el gas puja un 25%
- [ ] Per entendre un Excel d'escenaris que t'ha passat finances
- [x] Per predir on estarà el canvi euro/dòlar d'aquí a 6 mesos
Explicació: Claude és excel·lent calculant què passaria en cada hipòtesi, però ningú pot predir el mercat de divises. Les hipòtesis les has de treure de fonts fiables.
:::

## Victòria

Tens un quadre d'escenaris que respon en segons a "i si puja el gas?" o "i si cau l'euro?", i saps llegir l'Excel de finances sense demanar-li a ningú. A la propera reunió amb la directora, seràs tu qui porti els números.

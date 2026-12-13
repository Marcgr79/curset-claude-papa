---
modul: M07
leccio: L02
titol: Marges i preus mínims
durada_min: 15
nivell: intermedi
objectius:
  - Calcular i entendre el marge per producte a partir d'una llista de preus i costos
  - Saber el preu mínim per mantenir un marge objectiu
  - Distingir marge sobre venda i recàrrec sobre cost
material: [05-material-practica/excels/llista-preus-costos-2026.xlsx]
---

# Marges i preus mínims

:::perque
En una negociació, la pregunta clau és: **fins on puc baixar?** Si tens clar el marge de cada producte i el preu mínim per no perdre diners, negocies amb molta més seguretat. Claude t'ho calcula en segons, producte per producte, i t'ho deixa en una taula per portar a la reunió.
:::

## Un moment de teoria (2 minuts)

Dues paraules que sovint es confonen, i que Claude també pot confondre si no li ho dius:

- **Marge sobre venda** = (preu − cost) ÷ preu. És el que normalment fa servir el departament financer.
- **Recàrrec sobre cost** (*markup*) = (preu − cost) ÷ cost. Surt un número més alt.

Exemple amb el **Vallacryl E-45**: preu de tarifa **1,89 €/kg**, cost total **1,51 €/kg** (matèria primera 1,12 + energia 0,22 + logística 0,08 + altres 0,09). Guanyes 0,38 €/kg.
- Marge sobre venda: 0,38 ÷ 1,89 = **20,1%**
- Recàrrec sobre cost: 0,38 ÷ 1,51 = **25,2%**

Mateix negoci, dos números diferents. Digues sempre a Claude quin vols.

## Pas 1 — El marge de cada producte

Puja `llista-preus-costos-2026.xlsx` (30 productes de Químiques del Vallès, en €/kg) i escriu:

:::prompt
Aquest Excel té, per a cada producte, el preu de tarifa 2026 i els costos en €/kg (matèria primera, energia, logística i altres). Explica'm primer en 3 línies com està muntat el full. Després, per a cada família de producte, digues-me:
- el marge sobre venda mitjà, (preu − cost) / preu
- el producte amb més marge i el que en té menys

I fes-me una llista dels productes amb un marge inferior al 15%.
:::

Aquest Excel ja té una columna de marge calculada amb fórmules. **Compara-la** amb el que et diu Claude: si coincideixen, vas bé. Hauries de trobar 6 productes per sota del 15%, entre ells el Valltex DOTP.

:::consell
Que un Excel ja tingui fórmules no vol dir que no et calgui Claude: li pots demanar que t'**expliqui** el full ("què calcula la columna R?"), que en trobi errors o que en tregui conclusions. Molt útil amb Excels que t'envien altres departaments.
:::

## Pas 2 — Fins on puc baixar? (el cas real)

Recordes la reclamació de l'Ana Ruiz (M6-L02)? Polimers Iberia paga el DOTP a **1,62 €/kg** (amb el seu 5% de descompte), li has anunciat **1,75** per al 2027 i té una oferta de la competència a **1,66**. El teu cost és d'**1,48 €/kg** i el 2027 pujarà un 7%.

:::prompt
Faig números per a una negociació del plastificant DOTP. Cost 2026: 1,48 €/kg. Cost previst 2027: +7%.

1. Quin marge sobre venda tinc ara a 1,62 €/kg (amb el cost 2026)?
2. Amb el cost 2027, quin marge tindria a 1,75 €/kg, a 1,70 €/kg i a 1,66 €/kg (el preu de la competència)?
3. Quin és el preu mínim per tenir un 12% de marge el 2027? I un 15%?
4. Què em recomanes mirar abans de decidir si igualo l'oferta de la competència?

Mostra'm els càlculs pas a pas perquè els pugui comprovar.
:::

Comprova-ho: ara el marge és d'un **8,6%**; amb el cost 2027 (1,58 €/kg), a 1,75 queda en un **9,5%**, a 1,70 en un **6,8%** i a 1,66 en només un **4,6%**. Per tenir un 12% caldria cobrar uns **1,80 €/kg**. Conclusió de comercial: aquest client és important, però en DOTP gairebé no hi ha marge per regalar.

:::consell
"Mostra'm els càlculs pas a pas" és la frase màgica de tot aquest mòdul. Et permet revisar ràpidament si ha fet servir el número correcte i, de passada, et serveix per explicar-ho a la teva directora.
:::

## Pas 3 — La taula per a la negociació

:::prompt
Torna a l'Excel de preus. Fes-me una taula d'una pàgina per portar a les negociacions anuals amb, per a cada producte: preu de tarifa 2027, preu objectiu (−2% sobre tarifa), preu mínim per a un 15% de marge amb el cost 2027, i el descompte màxim en % que això representa sobre la tarifa. Genera-la com a fitxer Excel descarregable, amb les fórmules a les cel·les (no només els valors), perquè hi pugui canviar els costos.
:::

Descarrega l'Excel, obre'l i **canvia un cost** a mà: si les columnes es recalculen, les fórmules funcionen. `[CAPTURA: Excel generat per Claude amb les fórmules visibles a la barra de fórmules]`

:::compte
Aquesta taula és **informació molt sensible**: és exactament el que la competència i els clients voldrien veure. Fes-la amb costos ficticis o indexats al compte personal i, si la fas amb dades reals, que sigui amb les eines aprovades per l'empresa. I no l'enviïs mai per error a un client.
:::

:::exercici
**El teu full de negociació** (10 minuts)

1. Fes el pas 1 amb `llista-preus-costos-2026.xlsx` i compara els marges de Claude amb la columna de l'Excel.
2. Fes el pas 2 i comprova a mà (calculadora del mòbil) un dels resultats: (preu − cost) ÷ preu.
3. Demana l'Excel del pas 3 i comprova que les fórmules es recalculen quan canvies un cost.
4. Bonus: pregunta-li "Quins 3 productes són els més vulnerables si un client demana un 5% de descompte? Per què?".
:::

## Mini-test

:::quiz
P: Vens a 2,00 €/kg i et costa 1,60 €/kg. Quin és el marge sobre venda?
- [ ] 25%
- [x] 20%
- [ ] 40%
Explicació: (2,00 − 1,60) ÷ 2,00 = 0,40 ÷ 2,00 = 20%. El 25% seria el recàrrec sobre cost (0,40 ÷ 1,60).
:::

:::quiz
P: Per què has de dir a Claude si vols "marge sobre venda" o "recàrrec sobre cost"?
- [x] Perquè són dos càlculs diferents i donen números diferents
- [ ] Perquè Claude només sap calcular-ne un
- [ ] No cal, és el mateix
Explicació: Amb el mateix preu i cost, el marge sobre venda i el recàrrec donen percentatges diferents. Si no ho especifiques, pots acabar negociant amb el número equivocat.
:::

:::quiz
P: Demanes a Claude un Excel de preus mínims. Com comproves que és útil de veritat?
- [ ] Mirant si té colors
- [x] Canviant un cost a mà i veient si els preus mínims es recalculen
- [ ] Comptant les files
Explicació: Si l'Excel té fórmules, el pots reutilitzar quan canviïn els costos. Si només té valors, és una foto fixa.
:::

## Victòria

Saps el marge real de cada producte, has vist en números per què no pots igualar alegrement l'oferta de la competència en DOTP, i tens un full de negociació que es recalcula sol. A la propera negociació anual, decidiràs amb números, no amb intuïció.

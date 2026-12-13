---
modul: M10
leccio: L02
titol: Calculadora de preu i marge
durada_min: 20
nivell: intermedi
objectius:
  - Crear una calculadora de preu de venda, marge i preu mínim
  - Incloure costos reals del sector (matèria primera, energia, transport, divisa)
  - Fer-la servir per preparar una negociació
material: [05-material-practica/excels/llista-preus-costos-2026.xlsx]
---

# Calculadora de preu i marge

:::perque
Quan un client et diu "si em baixes un 4% firmem avui", has de saber en segons si encara guanyes diners. Aquesta calculadora et diu el marge real i el preu mínim al qual pots baixar, tenint en compte matèria primera, energia, transport i divisa. Te la fas una vegada i la fas servir tot l'any.
:::

## Pas 1 — Crea la calculadora (5 minuts)

Copia aquest prompt sencer. És llarg a propòsit: com més clar ets, millor eina tens a la primera.

:::prompt
Crea'm un artifact interactiu: una calculadora de preu i marge per a un comercial de productes químics. Tot en català, disseny net i professional, que es llegeixi bé també al mòbil.

ENTRADES (camps editables, amb valors d'exemple):
- Producte (text): "Vallacryl E-45"
- Volum de la comanda: 20 tones
- Cost de matèria primera: 1,12 €/kg
- Cost d'energia i producció: 0,22 €/kg
- Envàs i altres costos: 0,09 €/kg
- Transport: 1.400 € per comanda (s'ha de repartir per kg)
- Preu de llista: 1,89 €/kg
- Descompte al client: 3 %
- Termini de pagament: 60 dies, amb un cost financer del 4 % anual (calcula'l sobre el preu net)
- Moneda del client: EUR o USD, amb un camp de tipus de canvi (1 EUR = 1,12 USD)
- Marge mínim acceptable: 18 %

RESULTATS (en gran, a la dreta o a sota):
- Cost total per kg (suma de tot, transport i cost financer inclosos)
- Preu net per kg després de descompte (en EUR i, si cal, en USD)
- Marge en €/kg, marge en % sobre el preu net, i benefici total de la comanda en €
- Preu mínim per kg per complir el marge mínim, i el descompte màxim que puc donar sobre el preu de llista
- Un semàfor: verd si el marge supera el mínim, taronja si hi està a menys de 3 punts, vermell si hi està per sota

EXTRA:
- Un botó "Escenaris" que mostri una taula amb el marge si la matèria primera puja un 5 %, un 10 % i un 15 %.
- Explica sota els resultats, en una línia, com es calcula el marge.
:::

[CAPTURA: calculadora de preu i marge amb el semàfor verd i la taula d'escenaris]

## Pas 2 — Comprova-la (3 minuts)

Amb els valors d'exemple, fes tu el càlcul gros a mà o amb la calculadora del mòbil:
- Transport per kg: 1.400 € / 20.000 kg = **0,07 €/kg**
- Preu net: 1,89 × 0,97 = **1,83 €/kg** (arrodonit)

Si aquests dos números quadren, la resta de l'eina té bona base. Si no, digues-li a Claude exactament què no quadra.

Amb els valors d'exemple, la calculadora t'hauria de donar aproximadament (pot variar un cèntim segons com arrodoneixi el cost financer):
- Cost total: **1,51 €/kg** (el mateix que el Vallacryl de l'Excel de preus, més el cost financer)
- Marge: **17,5 %**, és a dir, **semàfor taronja**: per sota del 18 %, però a menys de 3 punts
- Preu mínim per al 18 %: **1,84 €/kg**, i descompte màxim: **2,4 %**

És a dir: amb un 3 % de descompte ja estàs una mica per sota del teu mínim.

:::consell
Pregunta-li: **"Explica'm pas a pas com calcules el marge i el preu mínim, amb els números d'exemple"**. Si l'explicació té sentit per a tu, la calculadora és de fiar. Si no, és el moment de corregir.
:::

## Pas 3 — Fes-la teva (5 minuts)

Ara adapta-la a com treballes tu. Alguns exemples de canvis que pots demanar a la mateixa conversa:

:::prompt
Canvis a la calculadora:
1. Afegeix un camp "Comissió de l'agent/distribuïdor (%)" que es resti del preu net.
2. Afegeix un selector d'Incoterm (EXW, FCA, DAP, DDP): amb EXW el transport ha de ser 0.
3. Afegeix un camp "Recàrrec energètic" en €/kg que se sumi al preu i surti separat al resultat.
4. Al final, un botó "Copiar resum" que copiï un text curt amb producte, volum, preu net i marge, per enganxar en un mail intern.
:::

:::compte
Aquesta calculadora és al teu **compte personal**, encara que la facis servir des del portàtil de l'empresa. **No hi posis els costos reals de l'empresa** (mòdul M3). Treballa amb les dades fictícies del curs o amb costos aproximats o indexats (per exemple, "matèria primera = 100"), i fes el càlcul final amb les dades reals a l'eina oficial de l'empresa.
:::

:::exercici
Simula una negociació:
1. Omple la calculadora amb un cas inventat: client "Detergents de l'Ebre SL", 40 tones de carbonat sòdic dens, preu de llista 0,43 €/kg, cost de matèria primera 0,21 €/kg, energia 0,08 €/kg, envàs 0,02 €/kg, transport 1.900 €, pagament a 90 dies (són les dades de l'Excel de preus, amb el transport real d'aquesta comanda).
2. El client demana un 5 % de descompte. Quin semàfor surt?
3. Quin és el descompte màxim que pots donar mantenint un 18 % de marge?
4. Mira la taula d'escenaris: si la matèria primera puja un 10 %, encara hi guanyes?

Solució aproximada: amb el 5 % de descompte surt **vermell** (marge d'un 11-12 %). I la sorpresa: **no hi ha cap descompte possible**, perquè ni a preu de llista arribes al 18 % (et quedes a prop del 16 %). Amb la matèria primera un 10 % més cara i el 5 % de descompte, el marge baixa a un 6-7 %. És un producte de marge baix: aquí no es negocia preu, es negocia volum o transport.
5. Opcional: obre `llista-preus-costos-2026.xlsx`, tria un producte i prova la calculadora amb les seves dades.
:::

:::quiz
P: El client et demana un descompte. Quina dada de la calculadora et diu fins on pots arribar?
- [ ] El cost de matèria primera
- [x] El preu mínim i el descompte màxim per complir el marge mínim
- [ ] El preu de llista
Explicació: Per això has posat un "marge mínim acceptable": la calculadora et retorna el preu per sota del qual ja no t'hi has de posar.
:::

:::quiz
P: Per què és important que el transport es reparteixi per kg?
- [x] Perquè en comandes petites el transport pesa molt més en el cost de cada kg
- [ ] Perquè el client paga el transport a part sempre
- [ ] No és important, el transport és un cost fix de l'empresa
Explicació: 1.400 € en 20 tones són 0,07 €/kg; en 5 tones són 0,28 €/kg. Pot ser la diferència entre guanyar i perdre.
:::

:::quiz
P: Vols fer servir la calculadora amb dades reals de costos de la teva empresa. Què és el més prudent?
- [ ] Posar-hi tots els costos reals i compartir-la amb l'enllaç
- [x] Fer-la servir amb costos aproximats o indexats i validar el número final amb les eines oficials de l'empresa
- [ ] No fer servir mai calculadores
Explicació: El teu compte és personal. Seguint el que vas veure al mòdul 3, les dades sensibles es queden a les eines de l'empresa.
:::

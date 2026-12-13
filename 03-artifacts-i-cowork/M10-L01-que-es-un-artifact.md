---
modul: M10
leccio: L01
titol: Què és un artifact (i quan val la pena)
durada_min: 12
nivell: intermedi
objectius:
  - Saber què és un artifact i on apareix
  - Crear el teu primer artifact en 5 minuts
  - Distingir quan és millor un artifact, un document o un Excel
material: []
---

# Què és un artifact (i quan val la pena)

:::perque
Un comercial fa els mateixos càlculs desenes de vegades: preu amb descompte, cost del transport, conversió de dòlars a euros, marge final. Amb un artifact, Claude et construeix una petita eina a mida que fas servir sempre que vulguis, fins i tot davant del client. És com tenir un informàtic a la teva disposició, però en 2 minuts.
:::

## Què és, en una frase

Un **artifact** és una peça que Claude crea **a part de la conversa**: una eina interactiva (calculadora, tauler, formulari), un document o una pàgina. S'obre en un panell al costat del xat, i la pots fer servir, modificar i compartir.

Pensa-hi així:
- **Xat normal** = Claude et respon amb text.
- **Artifact** = Claude et lliura una cosa que pots **fer servir**: botons, camps per omplir, gràfics que canvien.

[CAPTURA: conversa de Claude amb un artifact obert al panell de la dreta, amb camps per omplir i un resultat]

## Prova-ho ara: la teva primera eina (5 minuts)

Obre Claude (app d'escriptori o claude.ai) i copia aquest prompt:

:::prompt
Crea'm un artifact: una calculadora senzilla de conversió per a un comercial de productes químics.
- Camp 1: quantitat (número).
- Camp 2: unitat d'origen (kg, tones, lliures, litres).
- Si és litres, un camp per a la densitat en kg/L (per defecte 1,0).
- Resultat: la quantitat en kg i en tones, en gran i clar.
- Afegeix també un conversor de preu: de USD/tona a EUR/kg, amb un camp per al tipus de canvi (per defecte 1 USD = 0,89 EUR, és a dir, 1 EUR = 1,12 USD).
Disseny net i professional, en català, que es pugui fer servir bé també des del mòbil.
:::

En uns segons veuràs el panell amb la calculadora. **Prova-la**: posa 2.500 litres amb densitat 1,2. Hauria de dir 3.000 kg i 3 tones.

:::consell
Si Claude et contesta només amb text en lloc de crear l'eina, escriu: **"Fes-ho com a artifact interactiu"**. Amb paraules com "crea'm una eina", "calculadora" o "artifact" ho entén a la primera.
:::

:::compte
Comprova sempre l'eina amb **un càlcul que ja sàpigues fer** abans de fiar-te'n. Claude pot equivocar-se en una fórmula. Un cop comprovada, funciona igual cada vegada.
:::

## Quan és millor un artifact?

| Necessites... | Millor... |
|---|---|
| Fer el mateix càlcul moltes vegades amb números diferents | **Artifact** (calculadora) |
| Veure dades d'un cop d'ull i jugar-hi (filtrar per client, per any) | **Artifact** (dashboard) |
| Una cosa per enviar per correu, imprimir o signar | **Document** (Word/PDF) |
| Una taula que modificaràs tu o el controller amb fórmules | **Excel** |
| Una presentació per a un client | **PowerPoint** (mòdul M8) |

Regla ràpida: **si ho faràs servir, artifact; si ho enviaràs, document.**

:::exercici
1. Crea la calculadora de conversió amb el prompt de dalt.
2. Comprova-la amb 3 casos que coneguis de memòria (per exemple, 1 tona = 1.000 kg; 1.000 USD/t a 0,89 = 0,89 EUR/kg).
3. Si algun resultat no quadra, escriu a la conversa: "El resultat de ... hauria de ser ..., revisa la fórmula".
4. Pensa en **un càlcul que facis cada setmana** i apunta'l. El faràs servir a la lliçó 5.
:::

## On trobo després els meus artifacts?

- Dins de la conversa on el vas crear (el més fàcil: posa un bon nom a la conversa).
- A la llista d'artifacts del teu compte (secció **Artifacts** del menú lateral, o claude.ai/artifacts). Ho veurem a la lliçó 5.

:::quiz
P: Què és un artifact?
- [ ] Un fitxer adjunt que tu puges a Claude
- [x] Una eina, document o pàgina que Claude crea a part de la conversa i que pots fer servir i compartir
- [ ] Una funció només per a programadors
Explicació: L'artifact el crea Claude, s'obre al costat del xat i el pots fer servir sense saber programar.
:::

:::quiz
P: Has de calcular el marge de 20 ofertes diferents aquest mes. Què et convé més?
- [x] Un artifact tipus calculadora
- [ ] Un document de Word
- [ ] Demanar a Claude cada càlcul per separat
Explicació: Si repeteixes el mateix càlcul amb números diferents, una calculadora feta una vegada t'estalvia temps cada cop.
:::

:::quiz
P: Claude t'ha fet una calculadora. Què fas abans d'usar-la amb un client?
- [ ] Res, Claude no s'equivoca amb números
- [x] La comprovo amb un parell de càlculs que ja sé fer
- [ ] La comparteixo amb tot l'equip perquè la provin ells
Explicació: Una fórmula mal posada es repetiria a cada càlcul. Comprova-la una vegada amb casos coneguts.
:::

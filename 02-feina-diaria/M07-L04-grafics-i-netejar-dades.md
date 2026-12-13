---
modul: M07
leccio: L04
titol: Gràfics i netejar dades
durada_min: 15
nivell: intermedi
objectius:
  - Netejar un export desordenat (noms repetits, dates barrejades, duplicats)
  - Obtenir un Excel net per descarregar
  - Fer gràfics clars per a una reunió o una presentació
material: [05-material-practica/excels/export-comandes-desordenat.xlsx, 05-material-practica/excels/vendes-2025-2026.xlsx]
---

# Gràfics i netejar dades

:::perque
Els exports del CRM o de l'ERP arriben fets un desastre: el mateix client escrit de tres maneres, el mateix producte amb el codi o amb el nom, dates en formats diferents, preus amb "€" enganxat, quilos amb "kg" o amb punts de milers. Netejar-ho a mà és la feina més avorrida del món. Claude ho fa en un minut i, de passada, et fa el gràfic per a la reunió.
:::

## Pas 1 — Que trobi els problemes

Puja `export-comandes-desordenat.xlsx` i escriu:

:::prompt
Aquest Excel és un export de comandes obertes del CRM i està desordenat. Abans de canviar res, fes-me una llista de tots els problemes que hi veus: noms de client escrits de maneres diferents, el mateix producte escrit amb codi o amb nom, formats de data, números guardats com a text, duplicats, cel·les buides, etc. Per a cada problema, digues quantes files afecta i què proposes fer.
:::

Llegeix les propostes. Hi ha decisions que són teves, no de Claude. Per exemple: a l'export apareix "Polimers Iberia Portugal", que no és a la llista dels teus 12 clients. És una filial nova? Un error del CRM? Comandes de Polimers Iberia amb entrega a Portugal? Només tu ho pots saber (o esbrinar). **Digues-li-ho**.

## Pas 2 — Netejar i descarregar

:::prompt
D'acord amb les propostes, amb aquests matisos: "Polimers Iberia Portugal" no l'unifiquis amb Polimers Iberia SL; deixa-la separada i marca-la en groc per revisar. Fes servir els noms de client oficials i, per als productes, el codi QV-xxx més el nom comercial. Les files duplicades esborra-les però fes-me'n una llista. Torna'm un Excel net amb:
- una pestanya "Dades netes"
- una pestanya "Canvis fets" amb cada canvi (fila original, què hi havia, què hi has posat)
Que el pugui descarregar.
:::

La pestanya "Canvis fets" és la teva assegurança: pots revisar què ha tocat sense haver de comparar fila per fila.

:::consell
Desa aquest prompt. Si cada mes reps el mateix export desordenat, n'hi ha prou amb tornar-lo a enganxar. Al M12 aprendràs a convertir-lo en una **skill** (rutina) perquè ho faci sol, i al M11 a fer-ho directament sobre una carpeta del portàtil amb **Cowork** (si IT ho permet, i sempre amb fitxers ficticis o anonimitzats, mai amb carpetes de xarxa o OneDrive de l'empresa).
:::

## Pas 3 — Gràfics per a la reunió

Ara amb les vendes de 2 anys. Puja `vendes-2025-2026.xlsx`:

:::prompt
Fes-me 3 gràfics per a una reunió de vendes, senzills i llegibles en una pantalla:
1. Evolució mensual de la facturació 2025 vs 2026 (dues línies).
2. Facturació 2026 per client, de més a menys (barres horitzontals), amb la variació respecte al 2025.
3. Pes de cada família de producte en la facturació 2026.
Títols en català, sense colors estridents, i a sota de cada gràfic una frase amb la conclusió principal.
:::

Claude et mostrarà els gràfics a la conversa i te'ls pot donar com a imatge (PNG) per enganxar a PowerPoint. També pots demanar-li "posa'ls en un Excel amb gràfics nadius d'Excel" si vols poder-los editar després. `[CAPTURA: gràfic de línies 2025 vs 2026 generat a la conversa]`

:::consell
Si un gràfic no t'agrada, corregeix-lo com un mail: "posa les etiquetes amb el valor", "treu la llegenda", "fes-lo en blau i gris", "en lloc de pastís, barres". Per a les reunions, quasi sempre és millor un gràfic de barres que un de pastís.
:::

:::compte
Un gràfic convenç molt, també quan està malament. Comprova sempre que l'eix comenci a zero (si no, una caiguda del 3% sembla un desastre) i que les xifres quadrin amb el que ja has comprovat a la L01.
:::

:::exercici
**De l'export brut al gràfic** (10 minuts)

1. Fes el pas 1 amb `export-comandes-desordenat.xlsx`. Quants problemes ha trobat?
2. Pren tu almenys una decisió (què unificar, què no) i demana l'Excel net del pas 2.
3. Obre la pestanya "Canvis fets" i revisa 3 canvis a l'atzar.
4. Fes els 3 gràfics del pas 3 amb el fitxer de vendes i demana almenys una correcció de format.
5. Descarrega un gràfic com a imatge: el faràs servir al M8.
:::

## Mini-test

:::quiz
P: "Polimers Iberia SL" i "Polimers Iberia Portugal" apareixen a l'export. Qui decideix si són el mateix client?
- [ ] Claude, que ho veu a les dades
- [x] Tu, que coneixes els clients
- [ ] Ningú, s'han d'esborrar
Explicació: Claude pot proposar unificar noms semblants, però només tu saps si són la mateixa empresa o dues filials diferents.
:::

:::quiz
P: Per què és útil demanar una pestanya "Canvis fets"?
- [x] Per poder revisar què ha modificat Claude sense comparar fila per fila
- [ ] Perquè l'Excel quedi més bonic
- [ ] Perquè ho obliga la llei
Explicació: És una traça de tot el que ha canviat. Pots revisar-ne uns quants i, si alguna cosa no et convenç, demanar que la desfaci.
:::

:::quiz
P: En un gràfic de barres de facturació, l'eix vertical comença a 900.000 € en lloc de 0. Quin és el risc?
- [ ] Cap, queda més bonic
- [x] Diferències petites semblen enormes i pots treure conclusions equivocades
- [ ] El gràfic no es podrà imprimir
Explicació: Un eix que no comença a zero exagera les diferències. En una reunió, pot fer semblar una petita caiguda un desastre.
:::

## Victòria

Has convertit un export inservible en dades netes amb traça dels canvis, i tens tres gràfics llestos per a la reunió. El que abans era una tarda, ara són 10 minuts.

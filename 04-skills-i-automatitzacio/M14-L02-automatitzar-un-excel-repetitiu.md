---
modul: M14
leccio: L02
titol: Automatitzar un Excel repetitiu
durada_min: 23
nivell: avancat
objectius:
  - Fer que Claude Code et construeixi una eina que ajunti diversos Excels
  - Aprovar els passos amb criteri
  - Tornar a fer servir l'eina el mes següent amb un sol clic
material: [05-material-practica/excels/vendes-mensuals/]
---

# Automatitzar un Excel repetitiu

:::perque
Cada mes, algú (potser tu) ajunta els Excels de vendes, en treu el total per client i regió i el compara amb l'any anterior. Són 45 minuts de copiar i enganxar. Avui fas que Claude Code et construeixi una eina que ho fa en 10 segons. I el mes que ve, també.
:::

## El material

A `05-material-practica/excels/vendes-mensuals/` hi ha 12 Excels, un per mes (`vendes-2026-01.xlsx` ... `vendes-2026-12.xlsx`), amb les vendes de Químiques del Vallès per client, producte, regió, kg i euros. Tots tenen el mateix format, com els informes que reps cada mes.

## Pas 1 — Prepara la carpeta (3 minuts)

Fes-ho a l'ordinador que vas triar a la L01: el portàtil de l'empresa (si IT ho ha autoritzat) o el de casa.

1. Crea a l'Escriptori la carpeta `informe-vendes`.
2. A dins, crea una subcarpeta `entrada`.
3. **Copia** (no moguis) els 12 Excels de `vendes-mensuals` a `informe-vendes\entrada`.

:::compte
Treballa **sempre amb còpies**. Si alguna cosa surt malament, els originals continuen intactes.
:::

## Pas 2 — Demana l'eina (10 minuts)

1. A l'app de Claude, pestanya **Code** > **+ New**.
2. Entorn **Local**, carpeta `informe-vendes`.
3. Mode **Plan** (primer et proposarà un pla).
4. Enganxa:

:::prompt
No sé programar, explica-m'ho tot en paraules senzilles. A la carpeta "entrada" hi ha 12 Excels de vendes mensuals amb el mateix format (el mes surt al nom del fitxer, p. ex. vendes-2026-03.xlsx, i la capçalera de la taula és a la fila 3). Vull una eina que pugui tornar a fer servir cada mes, que:

1. Llegeixi tots els Excels de la carpeta "entrada".
2. Creï un Excel nou a la carpeta "sortida" anomenat "resum-vendes.xlsx" amb 3 fulls: "Per client" (total kg i euros per client i mes), "Per regió" (igual, per regió) i "Top productes" (els 10 productes amb més facturació).
3. Afegeixi un gràfic de barres de facturació mensual.
4. No modifiqui mai els fitxers de la carpeta "entrada".

Al final, crea un fitxer "EXECUTAR.bat" perquè el mes que ve només hagi de fer doble clic. Abans de fer res, explica'm el pla i què hauré d'aprovar.
:::

5. Llegeix el pla. Si l'entens i et sembla bé, aprova'l.
6. Durant la feina, Claude et demanarà permisos (crear fitxers, executar coses). Per a cada un, llegeix què vol fer. Si dubtes, pregunta: "Què fa exactament això?".

[CAPTURA: Claude Code demanant permís per crear un fitxer, amb els botons per aprovar o rebutjar]

:::consell
És normal que Claude hagi d'instal·lar alguna peça perquè el programa pugui llegir Excels. T'ho demanarà i t'explicarà què és. Si alguna cosa falla, no et preocupis: Claude Code llegeix l'error i ho torna a provar ell sol.
:::

## Pas 3 — Comprova el resultat (5 minuts)

1. Obre `informe-vendes\sortida\resum-vendes.xlsx`.
2. Comprova **un número a mà**: obre un dels Excels d'entrada, suma les vendes d'un client en aquell mes i mira si quadra amb el resum.

:::compte
Igual que amb el xat: **verifica com a mínim una xifra** abans de fiar-te de l'eina. Si quadra un número, és molt probable que quadri tot. Si no quadra, digues-ho a Claude Code: "El total de Polimers Iberia el març no quadra, hauria de ser X. Revisa-ho".
:::

## Pas 4 — Fes-la servir el mes que ve (5 minuts)

Simula el mes següent:

1. Esborra el fitxer de `sortida`.
2. Treu 2 Excels de la carpeta `entrada` (com si fos un altre mes).
3. Fes **doble clic a `EXECUTAR.bat`**.
4. Comprova que s'ha creat un resum nou.

Ja tens una eina teva. Sense obrir Claude.

:::exercici
1. Fes els Passos 1 a 4.
2. Demana una millora a la mateixa sessió de Code: "Afegeix un full 'Comparativa' amb la variació percentual de cada client respecte al mes anterior, i marca en vermell els que baixen més d'un 10%".
3. Torna a executar `EXECUTAR.bat` i comprova el full nou.
4. (Opcional) Pensa en la teva tasca repetitiva de la L01. **No la provis amb fitxers reals de l'empresa** en el teu compte personal: munta un parell d'Excels inventats amb el mateix format i fes l'eina amb aquests. Si funciona i la vols fer servir de veritat, és un bon argument per demanar a IT un compte de Claude d'empresa.
:::

## Mini-test

:::quiz
P: Claude Code et demana permís per "esborrar tots els fitxers de la carpeta entrada". Què fas?
- [ ] Ho aprovo, ell sabrà per què
- [x] Ho rebutjo i li pregunto per què ho vol fer, ja que li vaig dir que no toqués l'entrada
- [ ] Tanco l'app
Explicació: Els permisos són per això: si una acció no quadra amb el que li has demanat, rebutja-la i pregunta.
:::

:::quiz
P: Per què li hem demanat un fitxer EXECUTAR.bat?
- [ ] Perquè és obligatori
- [x] Perquè el mes que ve puguis fer servir l'eina amb un doble clic, sense obrir Claude
- [ ] Per fer-ho més complicat
Explicació: La gràcia de Claude Code és crear eines reutilitzables. El .bat és el "botó" per tornar-la a fer servir.
:::

:::quiz
P: L'eina ha generat el resum. Què fas abans d'enviar-lo a la Montse?
- [ ] L'envio directament
- [x] Comprovo almenys una xifra a mà amb els Excels originals
- [ ] El torno a generar 3 vegades
Explicació: Verificar una mostra et dona confiança que els càlculs són correctes.
:::

## Victòria

Has construït la teva primera eina sense escriure codi. 45 minuts al mes convertits en un doble clic.

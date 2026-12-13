# Guia d'estil i format de contingut

## To
- Català clar i proper, tractant-lo de **tu**. Frases curtes. Zero argot tècnic sense explicar-lo (si cal, enllaç al glossari).
- Pensa en un comercial sènior intel·ligent però no tècnic: respecta la seva experiència, parla de **resultats de negoci** (temps estalviat, millors ofertes, clients més ben preparats).
- Cada lliçó comença amb **per què li importa a ell** i acaba amb una victòria concreta.
- Exemples sempre del seu món: químiques, distribuïdors, plantes de producció, pujades de preu per energia/matèries primeres, REACH, fitxes de seguretat, negociació anual de contractes, viatges.
- Empreses, clients i persones dels exemples: **inventats** (p.ex. "Químiques del Vallès SA", "Polimers Iberia", client "Ana Ruiz"). Mai marques reals de la seva empresa.

## Exactitud
- El curs ensenya productes de Claude que canvien sovint. **Verifica les funcions a la documentació oficial actual** (support.claude.com, docs.claude.com, claude.com) abans d'afirmar com funciona res (Cowork, skills, scheduled tasks, Projects, memòria, connectors, Windows). Si alguna cosa no està disponible a Windows o al pla Pro, digues-ho.
- On una passa depèn de la interfície, descriu-la per noms de botons i deixa un marcador `[CAPTURA: descripció]` per afegir una captura més endavant.

## Format dels fitxers de lliçó
Una lliçó = un fitxer Markdown: `MXX-LYY-titol-curt.md` (p.ex. `M06-L02-respondre-reclamacions.md`), dins la carpeta del bloc. A més, cada mòdul té `MXX-00-index.md` amb títol, objectius, durada i llista de lliçons.

Capçalera obligatòria:
```
---
modul: M06
leccio: L02
titol: Respondre una reclamació per pujada de preu
durada_min: 15
nivell: basic | intermedi | avancat
objectius:
  - ...
material: [05-material-practica/mails/reclamacio-pujada-preu.txt]
---
```

Blocs especials (la web els renderitza amb estil propi). Usa exactament aquesta sintaxi:
```
:::perque
Per què t'importa (2–3 frases).
:::

:::prompt
Text del prompt que el Papa copiarà tal qual (amb botó "Copiar").
:::

:::exercici
Instruccions pas a pas de l'exercici pràctic.
:::

:::consell
Truc o bona pràctica.
:::

:::compte
Advertència (dades confidencials, verificar xifres...).
:::

:::quiz
P: Pregunta?
- [ ] Resposta incorrecta
- [x] Resposta correcta
- [ ] Resposta incorrecta
Explicació: per què és la correcta.
:::
```
Pots posar diversos `:::quiz` seguits. Res d'HTML dins el Markdown.

## Durada
Lliçons de 10–20 min. Mòduls de 3–5 lliçons. Prioritza la pràctica sobre la teoria (≥50% de cada lliçó ha de ser "fes-ho").

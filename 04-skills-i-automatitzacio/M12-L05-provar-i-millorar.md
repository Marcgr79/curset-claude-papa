---
modul: M12
leccio: L05
titol: Provar i millorar les teves skills
durada_min: 13
nivell: intermedi
objectius:
  - Saber si Claude ha fet servir una skill
  - Arreglar una skill que no s'activa o que no fa el que vols
  - Mantenir les skills ordenades (activar, desactivar, esborrar)
material: [05-material-practica/skills-llestes/oferta-preu.zip]
---

# Provar i millorar les teves skills

:::perque
Una skill és com un procediment intern: la primera versió mai és perfecta. La bona notícia és que millorar-la costa 2 minuts i, un cop afinada, et funciona igual de bé durant mesos.
:::

## Com saps si Claude l'ha fet servir?

Mentre Claude treballa, mostra el que està fent. Si veus que **llegeix la skill** (apareix el seu nom, per exemple "oferta-preu"), l'ha fet servir. Si no estàs segur, pregunta-li directament:

:::prompt
Has fet servir alguna skill per a aquesta resposta? Quina i per què?
:::

[CAPTURA: procés de Claude desplegat mostrant que ha llegit la skill oferta-preu]

## Problema 1 — Claude no la fa servir

Gairebé sempre és culpa de la **descripció**: és massa vaga o no té les paraules que tu fas servir. Per exemple, la skill diu "oferta" però tu sempre dius "cotització" o "presupuesto".

Solució en 2 passos:

1. Per sortir del pas, crida-la directament: digues "Fes servir la skill oferta-preu".
2. Arregla la descripció perquè la propera vegada la trobi sola:

:::prompt
La meva skill "[NOM]" no s'activa quan dic coses com "[COM HO DEMANES TU, 2-3 EXEMPLES]". Reescriu-ne la descripció (menys de 200 caràcters) perquè Claude la reconegui amb aquestes frases, i dona'm el .zip actualitzat.
:::

Després puja el .zip nou (mira el Pas "Substituir una skill" més avall).

## Problema 2 — La fa servir, però el resultat no t'agrada

Aquí el problema són les **instruccions**. Digues-li exactament què vols diferent, com faries amb el becari:

:::prompt
He fet servir la skill "[NOM]" i el resultat té aquests problemes: [P. EX. "massa llarg", "no posa el termini d'entrega", "el to és massa fred amb clients de fa anys"]. Actualitza'n les instruccions perquè no torni a passar i dona'm el .zip nou.
:::

:::consell
Apunta't en una nota del mòbil les coses que corregeixes sovint a mà. Cada 2-3 setmanes, passa la llista a Claude i actualitza la skill. Al cap d'un mes, la skill escriu exactament com tu.
:::

## Substituir una skill per una versió nova

1. **Customize > Skills**.
2. Al costat de la skill antiga, clica **...** i després **Delete** (Esborrar). Confirma.
3. Puja el .zip nou amb **+ > Upload a skill**.

Abans d'esborrar-la, si vols guardar-te la versió antiga, fes **... > Download**.

[CAPTURA: menú "..." d'una skill amb les opcions Download i Delete]

## Mantenir l'ordre

- **Desactiva** (interruptor) les skills que no facis servir durant una temporada. Així Claude no s'hi confon.
- **No en facis dues de molt semblants** ("oferta-preu" i "cotitzacio-client"): Claude no sabrà quina triar. Millor una sola de bona.
- Les skills que crees són **només teves**. Amb un compte personal no es comparteixen amb ningú (si algun dia l'empresa us dona un compte de Claude d'empresa, allà sí que es poden compartir amb l'equip). Si un company les vol, li pots passar el .zip (descarregat amb **... > Download**) perquè les instal·li ell.

:::compte
Si passes una skill a un company, revisa abans que no tingui cap dada que no hagi de veure: preus, noms de clients reals, marges. Recorda: les dades van a la conversa, no a la skill.
:::

:::exercici
1. Agafa la skill **oferta-preu** i demana una oferta dient-ho a la teva manera, sense la paraula "oferta". Per exemple: "Fes-me un presupuesto per a Lusoquímica, 20 tones d'isopropanol".
2. Comprova si l'ha fet servir (pregunta-li-ho).
3. Si no l'ha fet servir, fes servir el prompt del Problema 1 perquè reconegui "presupuesto" i "cotització".
4. Agafa la **teva** skill de la L04 i fes-hi una millora amb el prompt del Problema 2.
5. Substitueix la versió antiga per la nova i torna-la a provar en una conversa nova.
:::

## Mini-test

:::quiz
P: Claude no fa servir la teva skill quan dius "cotització". Què és el més probable?
- [x] La descripció no inclou aquesta paraula o és massa vaga
- [ ] La skill està trencada i s'ha de tornar a fer
- [ ] Cal reiniciar l'ordinador
Explicació: Claude tria les skills per la descripció. Si no hi surten les teves paraules, no la relaciona.
:::

:::quiz
P: Com actualitzes una skill amb una versió millorada?
- [ ] L'edito directament al Windows
- [x] Esborro la versió antiga a Customize > Skills i pujo el .zip nou
- [ ] No es pot actualitzar, se n'ha de fer una de nova amb un altre nom
Explicació: Esborres l'antiga (si vols, abans la descarregues) i puges la nova. Així no en tens dues de repetides.
:::

:::quiz
P: Tens 2 skills molt semblants per fer ofertes. És bona idea?
- [ ] Sí, com més skills millor
- [x] No, Claude pot dubtar quina fer servir. Millor ajuntar-les en una
- [ ] Només si tenen noms diferents
Explicació: Skills que se solapen confonen Claude. Millor poques i ben definides.
:::

## Victòria

Ja no depens de les skills "de fàbrica": saps arreglar-les i adaptar-les a la teva manera de treballar. **Mòdul 12 completat.**

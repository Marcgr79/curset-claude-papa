---
modul: M12
leccio: L01
titol: Què és una skill (i què no)
durada_min: 12
nivell: intermedi
objectius:
  - Entendre què és una skill amb un exemple del teu dia a dia
  - Distingir skill, prompt i Projecte
  - Identificar 3 rutines teves que podrien ser una skill
material: []
---

# Què és una skill (i què no)

:::perque
Ja saps demanar bé les coses a Claude. El problema és que cada vegada has de tornar a explicar com vols l'oferta, quin format té l'informe de visita, quin to fas servir amb una queixa. Una skill és la manera d'explicar-ho **una sola vegada** i que Claude ho recordi sempre. Menys temps escrivint prompts, resultats més iguals i més teus.
:::

## La idea en 1 minut

Pensa en un becari nou. El primer dia li expliques: "Quan preparis una visita, fes-me sempre això: 1) qui és el client i què ens compra, 2) com van les vendes, 3) temes pendents, 4) tres preguntes per fer-li, i tot en una pàgina". Ho escrius en un full i el becari el guarda al calaix.

Una **skill** és aquest full. És un document amb instruccions (i, si cal, plantilles o exemples) que Claude té guardat. Quan li demanes una cosa que encaixa amb una skill, Claude obre el calaix, llegeix el full i ho fa com tu li vas dir.

El més important: **no l'has de cridar**. Claude llegeix la descripció de cada skill i decideix sol quan li toca fer-la servir. Si dius "demà vaig a veure l'Ana Ruiz de Polimers Iberia, prepara'm la visita", Claude reconeix que això és feina de la skill de visites.

## Skill, prompt o Projecte?

Són tres eines diferents i es complementen:

| | Què és | Exemple | Quan l'uses |
|---|---|---|---|
| **Prompt** | Una petició puntual | "Reescriu aquest mail més formal" | Coses d'un sol cop |
| **Projecte** (M5) | Un espai amb el teu context: qui ets, productes, clients | "La meva feina" amb el catàleg i les instruccions | Perquè Claude et conegui |
| **Skill** | Una recepta pas a pas per a una tasca que repeteixes | "Oferta de preu": sempre els mateixos apartats, càlculs i to | Rutines que fas cada setmana |

Una manera fàcil de recordar-ho: el **Projecte** diu *qui ets*, la **skill** diu *com fas una feina concreta*.

:::consell
Claude ja porta algunes skills de fàbrica que fa servir sense que te n'adonis: per exemple, les que li permeten crear Excels, Word, PowerPoint i PDF. Quan al M7 o al M8 et va generar un fitxer, ja estaves fent servir skills.
:::

## Quan val la pena fer una skill?

Fes-te tres preguntes:

1. **Ho faig com a mínim un cop al mes?**
2. **Sempre ho faig més o menys igual** (mateixos apartats, mateix format)?
3. **M'emprenya haver de tornar a explicar com ho vull?**

Si dius tres "sí", tens una skill.

## Prova-ho ara: troba les teves rutines

Obre Claude (dins el teu Projecte "La meva feina", si el tens) i enganxa això:

:::prompt
Soc comercial (Key Account Manager) de productes químics i viatjo molt. Fes-me 8 preguntes curtes, una per una, sobre la meva setmana de feina típica. Amb les respostes, proposa'm 5 tasques repetitives que podria convertir en "skills" de Claude (rutines guardades). Per a cada una, digues: nom curt, què faria, quant temps em podria estalviar al mes i què li hauria d'explicar jo perquè ho fes bé. Ordena-les de més a menys útil.
:::

Respon les preguntes amb sinceritat i sense pressa. Al final tindràs una llista de candidates.

:::exercici
1. Fes el prompt anterior i respon les 8 preguntes.
2. De les 5 propostes, tria'n **una** que no sigui cap d'aquestes quatre (que ja te les donem fetes a la L03): preparar visita, oferta de preu, informe de visita, resposta a reclamació.
3. Apunta-la en un paper o en una nota del mòbil: nom de la skill + 3 passos que sempre fas. La crearàs a la lliçó 4.
:::

:::compte
Una skill és un document que queda guardat al teu compte. **No hi posis preus reals de clients, contractes ni dades personals** dins de la skill. Les dades concretes les dones cada vegada a la conversa (i anonimitzades, com vas aprendre al M3). La skill només ha de contenir el "com".
:::

## Mini-test

:::quiz
P: Quina és la millor definició d'una skill?
- [ ] Un xat guardat que pots tornar a obrir
- [x] Una recepta amb instruccions que Claude guarda i aplica cada vegada que fas aquella tasca
- [ ] Un programa que has d'instal·lar al Windows
Explicació: Una skill és un conjunt d'instruccions (i plantilles, si cal) que Claude té guardades i fa servir quan detecta que la tasca hi encaixa.
:::

:::quiz
P: Has de dir "fes servir la skill X" perquè Claude la faci servir?
- [ ] Sí, sempre
- [x] No, normalment Claude la detecta sol pel que li demanes
- [ ] Només al mòbil
Explicació: Claude llegeix la descripció de cada skill activada i decideix quan aplicar-la. Si vols, també la pots demanar explícitament.
:::

:::quiz
P: On posaries la informació "Soc KAM de Químiques del Vallès i porto 12 clients industrials"?
- [ ] En una skill
- [x] A les instruccions del Projecte
- [ ] En un artifact
Explicació: Qui ets i el teu context van al Projecte. La skill explica com fer una tasca concreta.
:::

## Victòria

Ja tens clar què és una skill i tens apuntada **la teva primera candidata**. A la lliçó següent n'instal·les una de feta.

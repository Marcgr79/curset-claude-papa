---
modul: M05
leccio: L02
titol: Crear "La meva feina" amb instruccions
durada_min: 20
nivell: basic
objectius:
  - Crear el projecte "La meva feina"
  - Escriure unes instruccions completes amb l'ajuda de Claude
  - Comprovar que les instruccions funcionen
material: [05-material-practica/documents/plantilla-instruccions-projecte.txt]
---

# Crear "La meva feina" amb instruccions

:::perque
Aquest projecte serà la teva base de treball per a la resta del curs i, espero, per als pròxims anys. Unes bones instruccions fan que cada mail, oferta o informe surti ja amb el teu estil i el teu context.
:::

## Pas 1 — Crea el projecte (3 minuts)

1. Ves a **Projectes** (menú de l'esquerra) o directament a **claude.ai/projects**.
2. Clica **+ New project** (nou projecte), a dalt a la dreta.
3. Nom: **La meva feina**. Descripció: "Assistent per a la meva feina comercial". *(Claude no llegeix el nom ni la descripció: són per a tu.)*
4. Si et surten opcions avançades que no entens, deixa-les com estan.
5. Clica **Create project** (crear projecte).

[CAPTURA: formulari de nou projecte amb nom i descripció]

## Pas 2 — Escriu les instruccions amb ajuda (12 minuts)

No cal que les escriguis de zero. Fes que Claude t'entrevisti (com al mòdul 2).

:::exercici
1. Obre `05-material-practica/documents/plantilla-instruccions-projecte.txt`: és una plantilla amb els apartats que han de tenir unes bones instruccions.
2. **Fora del projecte**, en un **New chat** normal, enganxa:
:::

:::prompt
Vull crear unes instruccions per a un projecte de Claude que m'ajudi en la meva feina diària. Soc account executive (comercial sènior) en una gran empresa de productes químics, viatjo molt i escric mails en català, castellà i anglès. Entrevista'm amb preguntes, una a una, per saber: el meu rol, quins tipus de productes i clients porto (en termes generals, sense noms), quines tasques faig més, com m'agrada que siguin els mails (llargada, to, salutació i comiat), en quins idiomes, i què no vull que faci mai. Quan tinguis prou informació, redacta les instruccions completes en segona persona ("Ets l'assistent de..."), de màxim una pàgina, i inclou una secció de normes de confidencialitat: no demanar-me mai preus reals ni noms de clients, i recordar-me d'anonimitzar si enganxo dades sensibles.
:::

:::exercici
3. Respon les preguntes. **Sense noms de clients ni xifres reals**: les instruccions es queden guardades al teu compte personal, així que han de ser genèriques: "distribuïdors i fabricants de pintures, adhesius i detergents a Catalunya i el sud de França" és perfecte.
4. Quan et doni les instruccions, revisa-les. Demana canvis si cal ("afegeix que els mails en anglès siguin en anglès britànic", "treu aquesta part").
5. Copia el text final.
:::

## Pas 3 — Enganxa-les al projecte (2 minuts)

1. Torna al projecte **La meva feina**.
2. Clica **Set project instructions** (defineix les instruccions del projecte) o **Instructions**.
3. Enganxa el text i clica **Save instructions** (desa les instruccions).

[CAPTURA: finestra d'instruccions del projecte amb el text enganxat i el botó Desa]

Un exemple de com poden quedar (resumit):

> Ets l'assistent personal d'un account executive sènior d'una gran empresa química. Porta clients industrials (distribuïdors i fabricants de pintures, adhesius, detergents i plàstics) a Catalunya i el sud de França. Escriu mails clars i curts (màxim 10 línies), to proper però professional, en català, castellà o anglès segons el client. Signatura: "Salutacions cordials, J." Quan prepares visites, inclou sempre preguntes de descoberta i objeccions probables. Confidencialitat: no demanis mai preus reals, marges ni noms de clients; si veus dades sensibles en el que t'enganxo, avisa'm i proposa una versió anonimitzada. Si no estàs segur d'una xifra o d'una normativa, marca-la amb [VERIFICAR].

## Pas 4 — Prova-ho (3 minuts)

:::exercici
1. **Dins del projecte**, obre un xat nou (la caixa de text de la pàgina del projecte).
2. Escriu una cosa molt curta, **sense context**:
:::

:::prompt
Mail a un distribuïdor per avisar que el producte que demanen està en ruptura d'estoc 3 setmanes.
:::

:::exercici
3. Fixa't: el mail ja surt amb el teu to, la llargada que vols i la signatura, encara que no li has explicat res. Això és el projecte treballant.
4. Si alguna cosa no t'agrada, **no la corregeixis al xat**: corregeix les **instruccions** perquè valgui per sempre.
:::

:::quiz
P: Els mails del projecte surten massa llargs cada vegada. On ho arregles?
- [ ] A cada xat, dient "més curt"
- [x] A les instruccions del projecte, una sola vegada
Explicació: El que vols per sempre va a les instruccions.
:::

:::quiz
P: Què NO hi hauria de ser, a les instruccions del projecte?
- [ ] El teu rol i el tipus de clients en general
- [ ] Com t'agraden els mails
- [x] La llista dels teus clients amb els preus nets de cadascun
Explicació: Les instruccions segueixen el semàfor: res de dades vermelles.
:::

## Victòria

Tens el teu assistent personal configurat. A partir d'ara, **fes la feina del curs dins del projecte "La meva feina"**. **Marca la lliçó com a feta.**

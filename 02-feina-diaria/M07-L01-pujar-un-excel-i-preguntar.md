---
modul: M07
leccio: L01
titol: Pujar un Excel i fer-li preguntes
durada_min: 15
nivell: basic
objectius:
  - Adjuntar un Excel a una conversa
  - Fer preguntes de negoci en llenguatge normal
  - Comprovar que Claude ha entès bé les columnes
material: [05-material-practica/excels/vendes-2025-2026.xlsx]
---

# Pujar un Excel i fer-li preguntes

:::perque
Saps les preguntes que t'importen: quins clients creixen, quins cauen, quin producte et deixa més. Fins ara, respondre-les volia dir filtres i taules dinàmiques (o demanar-ho a algú). Ara les preguntes en català i en 20 segons tens la resposta, amb els números.
:::

## Pas 1 — Puja l'Excel

1. Obre una conversa nova a Claude (millor dins el teu Projecte "La meva feina").
2. Clica el botó **+** de la caixa de text i tria **Afegir fitxers**, o simplement arrossega l'Excel a la finestra `[CAPTURA: Excel arrossegat a la caixa de text de Claude]`.
3. Tria `vendes-2025-2026.xlsx` de la carpeta de material. Té les vendes de Químiques del Vallès als seus 12 clients, mes a mes, el 2025 i el 2026.

Un Excel de vendes normal queda molt per sota del límit de mida que admet Claude.

## Pas 2 — Primer, que t'expliqui què ha vist

Abans de preguntar res, comprova que l'ha entès bé:

:::prompt
Descriu-me aquest Excel: quines pestanyes i columnes té, quin període cobreix, quants clients i productes hi ha, i si veus alguna dada estranya (cel·les buides, valors negatius, duplicats). No facis cap anàlisi encara.
:::

:::consell
Aquest pas t'estalvia disgustos. Si Claude creu que la columna de quantitat és en tones i és en kg, totes les respostes seran errònies. Si hi ha algun dubte, aclareix-ho ara: "La quantitat és en kg i el preu en €/kg".
:::

## Pas 3 — Pregunta com ho faries a un analista

Ara, preguntes de comercial. Prova-les una a una:

:::prompt
Quins són els 5 clients que més han facturat el 2026 i com han evolucionat respecte al 2025, en € i en %?
:::

:::prompt
Quins clients han comprat menys el 2026 que el 2025? Ordena'ls per la caiguda en € i digues-me en quins productes han baixat (en kg).
:::

:::prompt
Hi ha algun client que hagi deixat de comprar algun producte durant els darrers 6 mesos, quan abans el comprava cada mes? És un senyal d'alerta: pot ser que ho estigui comprant a la competència.
:::

Aquesta darrera pregunta és or comercial: detecta clients que se t'escapen **abans** que te n'adonis.

## Pas 4 — Comprova una xifra

:::compte
Claude fa els càlculs executant codi sobre el teu fitxer, i normalment els encerta. Però pot malinterpretar una columna o un filtre. **Abans de fer servir una xifra en una reunió o un mail, comprova-la** a l'Excel original: per exemple, filtra un client i suma'n l'import. Si quadra, confia en la resta de l'anàlisi; si no, digues-li on s'ha equivocat.
:::

També pots demanar-li que t'ensenyi el camí:

:::prompt
Per a la xifra de facturació 2026 de Polimers Iberia, explica'm exactament quines files has sumat i quin filtre has fet servir, perquè ho pugui comprovar a l'Excel.
:::

:::exercici
**Les teves 10 preguntes** (10 minuts)

1. Puja `vendes-2025-2026.xlsx` i fes el pas 2.
2. Fes les 3 preguntes del pas 3. Pista per comprovar: a Polimers Iberia hauria de sortir-te una caiguda d'un 11% aproximadament (−10,7%), i a Nordhavn Plastics, encara més.
3. Escriu **3 preguntes teves**, les que realment et faries abans d'una reunió de vendes. Per exemple: "Quina regió ha crescut més?", "Quin és el preu mitjà per kg del Vallacryl E-45 per client?", "Quin mes del 2026 va ser el pitjor i per què?".
4. Tria una xifra de les respostes i comprova-la tu a l'Excel (filtre + suma).
5. Acaba amb: "Fes-me un resum de 5 línies amb el que hauria de saber el meu director comercial d'aquestes vendes".
:::

## Mini-test

:::quiz
P: Què és el primer que hauries de demanar després de pujar un Excel?
- [ ] La conclusió final directament
- [x] Que et descrigui les columnes i les dades que ha vist
- [ ] Que el torni a generar
Explicació: Comprovar que Claude ha entès bé l'estructura (unitats, períodes, columnes) evita que totes les respostes posteriors siguin errònies.
:::

:::quiz
P: Claude t'ha dit que un client ha caigut un 17%. Ho vols posar en un mail a la directora comercial. Què fas abans?
- [ ] Res, Claude no s'equivoca amb números
- [x] Comprovo aquesta xifra a l'Excel original o li demano quines files ha sumat
- [ ] L'arrodoneixo al 30% per si de cas
Explicació: Claude calcula bé, però pot haver aplicat un filtre o una columna equivocada. Les xifres que surten de la teva boca, les comproves tu.
:::

:::quiz
P: Quina pregunta aprofita millor Claude com a "analista comercial"?
- [ ] "Suma la columna D"
- [x] "Quins clients han deixat de comprar algun producte que abans compraven cada mes?"
- [ ] "Quantes files té l'Excel?"
Explicació: El valor és fer preguntes de negoci que a mà et costarien molt. Les sumes simples les fas igual de ràpid tu.
:::

## Victòria

Has interrogat dos anys de vendes en llenguatge normal i has trobat clients en risc sense fer cap taula dinàmica. La propera reunió de vendes hi arribaràs amb els deures fets.

---
modul: M03
leccio: L05
titol: Al·lucinacions — verifica les xifres
durada_min: 15
nivell: basic
objectius:
  - Reconèixer les situacions on Claude s'equivoca més
  - Fer servir 4 tècniques per verificar
  - Detectar errors en un informe fet amb IA
material: [05-material-practica/excels/llista-preus-costos-2026.xlsx, 05-material-practica/documents/informe-marges-amb-errors.txt]
---

# Al·lucinacions — verifica les xifres

:::perque
Un mail amb una frase una mica estranya no passa res. Una oferta amb un marge mal calculat o una normativa inventada sí. Davant d'un client, **la xifra equivocada és teva**, no de Claude. Aquesta lliçó t'ensenya a detectar-ho abans.
:::

## On s'equivoca més

1. **Xifres concretes que no li has donat**: preus de mercat, quotes de mercat, facturació d'una empresa, dates.
2. **Normativa i límits legals**: números de reglaments, límits de concentració, dates d'entrada en vigor.
3. **Càlculs llargs** sobre molts números (normalment els fa bé si té un Excel, però pot confondre una columna).
4. **Fonts i cites**: de vegades cita un estudi o un article que no existeix.
5. **Coses molt recents**, si no ha fet cerca web.

:::compte
Les al·lucinacions **sonen igual de segures** que les dades correctes. Claude no "dubta" en veu alta si no l'hi demanes. Per això la verificació l'has de fer tu.
:::

## Les 4 tècniques de verificació

1. **Demana-li d'on ho treu**: *"D'on has tret aquesta xifra? Indica la font o la cel·la de l'Excel."*
2. **Demana-li que marqui els dubtes**: *"Marca amb [VERIFICAR] qualsevol dada de la qual no estiguis segur."*
3. **Comprova'n una a mà**: si una de les tres xifres que mires a l'Excel és errònia, no et fiïs de la resta.
4. **Per a dades externes, ves a la font**: la web de l'ECHA per a REACH, la web del client per a la seva facturació, la teva llista de preus oficial per als teus preus.

:::prompt
Revisa la teva resposta anterior. Fes una llista de totes les xifres, dates i referències a normativa que hi has posat. Per a cadascuna, digues si surt del document que t'he donat (i d'on exactament), si és coneixement general, o si no n'estàs segur. Sigues honest.
:::

:::exercici
Caça d'errors (12 minuts):

1. Obre `05-material-practica/documents/informe-marges-amb-errors.txt`. És un petit informe de marges "fet amb IA" sobre l'Excel `llista-preus-costos-2026.xlsx`. **Té 3 errors amagats.**
2. **Primer, busca'ls tu**: obre l'Excel i comprova les xifres de l'informe. Quants en trobes?
3. Ara **New chat**, adjunta l'Excel i l'informe i enganxa:
:::

:::prompt
Aquí tens un Excel de preus i costos i un informe de marges que algú ha fet a partir d'aquest Excel. Comprova una per una totes les xifres i afirmacions de l'informe contra l'Excel. Fes una taula: afirmació, valor a l'informe, valor real a l'Excel, correcte/incorrecte.
:::

:::exercici
4. Compara els errors que has trobat tu amb els que troba Claude. Els ha trobat tots? N'ha marcat algun que en realitat era correcte?
5. Conclusió: **Claude és un molt bon revisor, però la darrera comprovació és teva.**
:::

:::consell
Un hàbit que val or: abans d'enviar qualsevol oferta o informe amb números, **comprova'n 2 o 3 a l'atzar a l'Excel original**. Són 2 minuts i et poden estalviar un disgust.
:::

:::quiz
P: Claude et diu que "el límit de concentració d'aquesta substància és del 0,1% segons l'annex XVII de REACH". Què fas?
- [ ] El poses directament a la presentació per al client
- [x] Ho comproves a la font oficial (ECHA) abans de fer-ho servir
- [ ] Li preguntes si n'està segur i, si diu que sí, ho fas servir
Explicació: Les referències normatives són un punt típic d'al·lucinació. "N'estàs segur?" no és una verificació; anar a la font, sí.
:::

:::quiz
P: Quina és la millor pregunta per detectar dades inventades?
- [ ] "Està bé això?"
- [x] "Per a cada xifra, digues d'on surt exactament o si no n'estàs segur."
- [ ] "Torna-ho a fer."
Explicació: Obligar-lo a justificar cada dada fa aflorar les que no tenen base.
:::

:::quiz
P: Revises 3 xifres a l'atzar d'una anàlisi i una és incorrecta. Què fas?
- [ ] Corregeixes aquella i ja està
- [x] Desconfies de tota l'anàlisi i la revises sencera (o la fas refer)
Explicació: Si n'hi ha una d'errònia, n'hi pot haver més.
:::

## Victòria

Ja tens el criteri d'un professional: aprofites la velocitat de Claude però **tu controles la qualitat**. Has acabat el mòdul més important del curs. **Marca la lliçó i el mòdul com a fets!**

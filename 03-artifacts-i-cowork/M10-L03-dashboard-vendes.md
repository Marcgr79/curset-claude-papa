---
modul: M10
leccio: L03
titol: Dashboard de vendes a partir d'un Excel
durada_min: 20
nivell: intermedi
objectius:
  - Convertir un Excel de vendes en un tauler visual i interactiu
  - Afegir filtres per client, regió, producte i any
  - Fer-ne servir les conclusions per preparar una reunió
material: [05-material-practica/excels/vendes-2025-2026.xlsx]
---

# Dashboard de vendes a partir d'un Excel

:::perque
Abans de la reunió trimestral amb el teu cap, o abans de visitar un client, vols saber en 2 minuts: què ha pujat, què ha baixat i on hi ha oportunitats. Un dashboard t'ho mostra en gràfics que entens d'un cop d'ull, sense taules dinàmiques ni hores de formatar.
:::

## Pas 1 — Puja l'Excel i demana el tauler (5 minuts)

1. Obre una conversa nova a Claude.
2. Clica el **+** de la caixa de text i tria **Afegir fitxers** (o arrossega el fitxer a la finestra).
3. Selecciona `05-material-practica/excels/vendes-2025-2026.xlsx`.
4. Copia aquest prompt:

:::prompt
T'adjunto un Excel amb les vendes de 2025 i 2026 per client, regió, producte i mes.

Primer, mira les dades i digues-me en 3 línies què hi ha (columnes, període, nombre de clients) i si veus errors o dades estranyes.

Després crea'm un artifact: un dashboard de vendes interactiu, en català, amb:
- A dalt, 4 xifres clau: vendes totals 2026 en €, variació vs 2025 en %, tones venudes 2026 i preu mitjà €/kg.
- Un gràfic de línies de vendes mensuals 2025 vs 2026.
- Un gràfic de barres amb els 10 clients més grans de 2026 i la seva variació vs 2025 (verd si creix, vermell si baixa).
- Un gràfic de vendes per regió i un per família de producte.
- Filtres a dalt per regió, producte i client, que actualitzin tots els gràfics.
- A sota, un requadre "Què destaca" amb 3–5 conclusions escrites (clients que cauen, productes que creixen, concentració de risc).
Que es vegi bé en una pantalla de portàtil i que les xifres tinguin separador de milers.
:::

[CAPTURA: dashboard amb 4 xifres clau a dalt, gràfic de línies mensual i barres de clients]

:::consell
El primer pas ("digues-me què hi ha i si veus errors") és molt important: et confirma que Claude ha llegit bé l'Excel **abans** de construir res. Si diu alguna cosa estranya ("hi ha 3 clients amb el mateix nom escrit diferent"), corregeix-ho primer.
:::

## Pas 2 — Comprova una xifra (3 minuts)

Obre l'Excel tu mateix i comprova **una sola xifra**: per exemple, el total de vendes 2026 (suma de la columna d'import, filtrant per 2026). Si coincideix amb el dashboard, perfecte. Si no, digues-li a Claude quina xifra tens tu.

Xifres de referència de l'Excel de pràctica (full **Vendes**): vendes 2026 **8.828.155 €** (8,83 M€), **+1,6 %** respecte a 2025 (8,69 M€), unes **9.451 tones** i un preu mitjà de **0,93 €/kg**. L'Excel té també els fulls "Clients" i "Resum per regió": si el total del dashboard surt el doble o el triple, és que Claude ha sumat també aquests fulls. Digues-li que faci servir només el full Vendes.

:::compte
Les dades de l'Excel queden **dins** de l'artifact: qui tingui l'enllaç veurà tots els clients i imports. Aquí treballes amb l'Excel **fictici** del curs. **No pugis els Excels de vendes reals de l'empresa al teu compte personal**, ni des del portàtil de feina (mòdul M3). I un dashboard amb dades de l'empresa **no es comparteix mai** (lliçó 5).
:::

## Pas 3 — Fes-li preguntes (5 minuts)

El dashboard és el punt de partida. Ara pregunta a la mateixa conversa:

:::prompt
Mirant aquestes dades:
1. Quins 3 clients han baixat més en € i quin producte explica la baixada?
2. Hi ha algun client que compri menys productes que abans (que hagi deixat de comprar alguna família)?
3. Prepara'm 3 preguntes per fer al client que més ha caigut a la propera visita.
Afegeix al dashboard una pestanya "Alertes" amb aquests clients.
:::

Hauria de sortir-te que els tres clients que més baixen en euros són **Nordhavn Plastics** (−17 %), **Polimers Iberia** (−11 %) i **Lusoquímica** (−5 %).

:::exercici
1. Crea el dashboard amb l'Excel de pràctica.
2. Comprova el total de 2026 amb l'Excel.
3. Fes servir els filtres: quina regió ha crescut més? (Pista: en percentatge, **Nord**, +19,5 %; en euros, **França**, +121.000 €. Totes dues respostes són bones si saps quina mires.)
4. Demana la pestanya "Alertes" amb el prompt del Pas 3.
5. Escriu (o dicta) en 3 línies el que diries al teu cap a la reunió trimestral amb aquest dashboard davant.
:::

:::quiz
P: Per què li demanes primer a Claude que et digui què hi ha a l'Excel abans de fer el dashboard?
- [ ] Per perdre menys temps
- [x] Per confirmar que ha llegit bé les dades i detectar errors abans de construir res
- [ ] Perquè sense això no pot fer gràfics
Explicació: Si Claude interpreta malament una columna, tot el dashboard estarà malament. Val la pena el minut de comprovació.
:::

:::quiz
P: El total del dashboard no coincideix amb la teva suma a l'Excel. Què fas?
- [ ] Em fio del dashboard, Claude ha fet millor el càlcul
- [x] Li dic a Claude quina xifra tinc i li demano que revisi com ha calculat el total
- [ ] Esborro la conversa i torno a començar
Explicació: Corregir a la mateixa conversa és ràpid. Sovint és un filtre (anys, devolucions, files duplicades) que cal aclarir.
:::

:::quiz
P: Si un dashboard amb dades de clients es compartís amb "Anyone with the link", què veuria qui obrís l'enllaç?
- [ ] Només veurà els gràfics, no les dades
- [x] Podrà veure totes les dades que hi ha dins, clients i imports inclosos
- [ ] L'enllaç no funciona fora de la teva empresa
Explicació: Les dades formen part de l'artifact. Compartir-lo és com enviar l'Excel. Per això un artifact amb dades de l'empresa no es comparteix mai.
:::

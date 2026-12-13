---
modul: M03
leccio: L03
titol: Anonimitzar en 2 minuts
durada_min: 20
nivell: basic
objectius:
  - Convertir un mail real en una versió segura
  - Indexar o codificar dades d'un Excel abans de pujar-lo
  - Tornar a posar les dades reals al resultat final
material: [05-material-practica/documents/mail-amb-dades-sensibles.txt, 05-material-practica/excels/vendes-2025-2026.xlsx]
---

# Anonimitzar en 2 minuts

:::perque
Anonimitzar converteix informació groga en verda. És el que et permet fer servir Claude amb mails de clients, notes de visita i Excels de vendes sense exposar res. Amb pràctica, ho faràs en menys de 2 minuts.
:::

## Les 5 tècniques

| Tècnica | Abans | Després |
|---|---|---|
| **1. Noms → etiquetes** | Ana Ruiz, de Polimers Iberia | la compradora del Client A |
| **2. Treure contactes** | aruiz@..., 6xx xxx xxx | (esborrat) |
| **3. Preus → índex o %** | 1,80 €/kg, cost 1,44 €/kg | preu 100, cost 80 / "marge del 20%" |
| **4. Volums → rangs** | 487 tones | entre 400 i 500 tones / "volum mitjà-alt" |
| **5. Productes sensibles → genèrics** | Vallacryl E-45, codi QV-301 | "una emulsió acrílica" |

:::consell
**Guarda't la clau tu.** Fes una nota al marge (en paper o un fitxer al teu ordinador, **no a Claude**): "Client A = Polimers Iberia, índex 100 = 1,80 €/kg". Quan Claude et doni el resultat, tu canvies les etiquetes per les dades reals.
:::

## Com indexar preus (senzill)

Tria el preu d'un producte com a **100** i expressa la resta en relació a ell. Si el producte A val 1,80 €/kg i el B 2,60 €/kg:

- A = 100
- B = 2,60 / 1,80 × 100 = **144**

Claude pot analitzar perfectament marges, escenaris de pujada i comparacions amb índexs. Els percentatges no canvien.

:::exercici
Anonimitza un mail (8 minuts):

1. Obre `05-material-practica/documents/mail-amb-dades-sensibles.txt`. És un mail fictici d'Adhesius Navarra sobre la renovació d'un contracte, però fes com si fos real: està ple de dades que serien sensibles (noms, correus, referència de contracte, preus, volums, condicions).
2. **Abans de fer res amb Claude**, fes-ne una còpia i aplica-hi les 5 tècniques a mà. Fes la teva "clau" a part.
3. Revisa-ho: hi queda cap nom, cap xifra exacta, cap correu?
4. Ara sí: enganxa la versió anonimitzada a Claude i demana-li una resposta.
5. Copia la resposta i torna a posar-hi els noms reals amb la teva clau.
:::

:::compte
**No demanis a Claude que t'anonimitzi un text real.** Per fer-ho, primer li hauries d'enganxar l'original, i aleshores ja l'hi has donat. L'anonimització es fa **abans**, a mà o amb les eines de l'ordinador (Buscar i reemplaçar del Word, per exemple). Amb el text fictici de pràctica sí que pots provar-ho per comparar.
:::

:::exercici
Anonimitza un Excel (10 minuts):

1. Obre `05-material-practica/excels/vendes-2025-2026.xlsx` amb Excel (és fictici, però fes com si fos real).
2. **Desa'n una còpia** amb un altre nom: `vendes-ANONIM.xlsx`, en una carpeta **local** del portàtil (per exemple `Documents\Claude-Feina`), mai en una carpeta de xarxa o de OneDrive de l'empresa. Treballa sempre amb la còpia.
3. **Clients**: crea una pestanya nova "Clau" i copia-hi la llista de clients amb un codi al costat (C001, C002...). Després, a la pestanya de dades, substitueix els noms pels codis (Inici → **Buscar i seleccionar** → **Reemplaçar**). Finalment, **mou la pestanya "Clau" a un altre fitxer i esborra-la d'aquest**.
4. **Preus i imports**: afegeix una columna amb `=preu*0,83` (un factor que només tu saps), copia-la i enganxa-la **com a valors** (clic dret → Enganxar valors), i esborra la columna original. Fes el mateix amb els imports en euros. Si hi ha preus **i** costos, multiplica'ls tots dos **pel mateix factor**: així els marges en % no canvien.
5. **Persones de contacte, correus, telèfons**: són al full **Clients**. Esborra aquestes columnes (o el full sencer, si ja tens la clau a part). Fixa't que els noms de clients també surten als fulls **Vendes** i **Resum per regió**: reemplaça'ls a tots.
6. Comprova que el fitxer no té més pestanyes amagades (clic dret sobre les pestanyes → **Mostrar**).
7. Ara puja `vendes-ANONIM.xlsx` a Claude i pregunta: *"Quins 5 clients han baixat més de volum (kg) del 2025 al 2026, en percentatge?"*
8. Tradueix els codis amb la teva clau. Ja tens una anàlisi real sense haver exposat cap nom ni preu.

[CAPTURA: Excel amb la finestra Buscar i reemplaçar]
:::

:::compte
Els Excels amaguen coses: **pestanyes ocultes, columnes amagades, comentaris, noms al nom del fitxer** ("Preus_Polimers_Iberia_2027.xlsx"). Revisa-ho abans de pujar res.
:::

:::quiz
P: On has de guardar la "clau" que relaciona Client A amb el nom real?
- [ ] En el mateix xat de Claude, per tenir-ho tot junt
- [x] Fora de Claude: en paper o en un fitxer al teu ordinador
- [ ] A les instruccions del projecte
Explicació: Si la clau és a Claude, l'anonimització no serveix de res.
:::

:::quiz
P: Vols que Claude t'anonimitzi un mail real d'un client. Bona idea?
- [ ] Sí, ho farà més ràpid
- [x] No: per fer-ho, primer li hauries d'enviar l'original amb les dades
Explicació: L'anonimització es fa abans d'enviar res. Pots fer servir Buscar i reemplaçar.
:::

:::quiz
P: Multiplicar tots els preus (i costos) per 0,83 abans de pujar l'Excel. Afecta els percentatges de variació i de marge que calcularà Claude?
- [ ] Sí, els canvia tots
- [x] No, els percentatges i les comparacions es mantenen
Explicació: Si tots els preus es multipliquen pel mateix factor, les variacions en % i els rànquings no canvien.
:::

## Victòria

Ara pots fer servir mails i Excels de feina amb Claude **de manera segura**. Aquesta és l'habilitat que més valor et donarà en tot el curs. **Marca la lliçó com a feta.**

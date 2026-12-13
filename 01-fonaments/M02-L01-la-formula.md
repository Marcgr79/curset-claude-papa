---
modul: M02
leccio: L01
titol: La fórmula COFT — Context, Objectiu, Format, To
durada_min: 15
nivell: basic
objectius:
  - Recordar els 4 elements d'un bon prompt
  - Transformar un prompt pobre en un de bo
  - Aplicar-ho a un cas real de la teva setmana
material: [05-material-practica/documents/notes-visita-desordenades.txt]
---

# La fórmula COFT — Context, Objectiu, Format, To

:::perque
No cal aprendre trucs complicats. Amb 4 elements, gairebé tots els teus prompts donaran resultats bons a la primera. És com el briefing que faries a un col·laborador abans d'una visita: qui és el client, què volem aconseguir, què m'has de portar i com ens hem de presentar.
:::

## Els 4 elements

| Lletra | Què és | Exemple |
|---|---|---|
| **C — Context** | Qui ets, qui és l'altre, què ha passat | "Soc comercial d'additius; el client és un fabricant de pintures que fa 3 anys que ens compra." |
| **O — Objectiu** | Què vols aconseguir | "Vull que accepti la nova tarifa sense perdre volum." |
| **F — Format** | Com vols el resultat | "Un mail de màxim 8 línies", "una taula", "5 punts". |
| **T — To** | Com ha de sonar | "Proper però ferm", "molt formal", "tècnic". |

:::consell
Si només te'n recordes d'un, que sigui el **Context**. És el que més canvia el resultat.
:::

## Exemple complet

**Abans (sense fórmula):**
> Resumeix aquestes notes.

**Després (amb COFT):**

:::prompt
[C] Avui he visitat Pintures Mediterrània SA, un fabricant de pintures que ens compra l'emulsió acrílica Vallacryl E-45 i diòxid de titani. Aquestes són les meves notes desordenades de la visita.
[O] Vull un informe de visita per enviar al meu cap i tenir clar el seguiment.
[F] Estructura: 1) Assistents, 2) Temes tractats, 3) Oportunitats, 4) Problemes, 5) Pròxims passos amb responsable i data. Màxim una pàgina.
[T] Professional i concís, frases curtes.

Notes:
(enganxa aquí les notes)
:::

No cal que escriguis les lletres [C], [O]... Les hem posat perquè vegis cada part.

:::exercici
Practica amb unes notes reals de visita (10 minuts):

1. Obre `05-material-practica/documents/notes-visita-desordenades.txt`. Abans de copiar-lo, **llegeix-lo**: hi ha una línia amb una confidència que el client et va fer "en privat". Esborra-la abans d'enganxar res (és un bon assaig del que veurem al mòdul 3). Copia la resta.
2. A Claude, obre un **New chat**. Copia el prompt d'aquí dalt i substitueix "(enganxa aquí les notes)" pel text de les notes.
3. Llegeix l'informe. Té tots els apartats? S'ha inventat res que no fos a les notes?
4. Ara prova el prompt pobre "Resumeix aquestes notes" amb les mateixes notes en un altre xat. Compara.
:::

:::compte
Si a l'informe hi apareix una dada que **no era a les notes** (una xifra, una data, un nom), esborra-la o pregunta-li d'on l'ha tret. És una al·lucinació. Pots afegir sempre al prompt: *"No afegeixis cap informació que no sigui a les notes."*
:::

:::quiz
P: Quin dels 4 elements és el més important?
- [x] Context
- [ ] To
- [ ] Format
Explicació: Sense context, Claude escriu coses genèriques. Amb context, escriu per al teu client.
:::

:::quiz
P: "Fes una taula amb 3 columnes: producte, preu actual, preu nou". Quin element de la fórmula és?
- [ ] Context
- [ ] Objectiu
- [x] Format
Explicació: Indica com vols que et presenti el resultat.
:::

## Victòria

Tens un informe de visita llest per enviar al cap, fet a partir de notes caòtiques, en 3 minuts. **Marca la lliçó com a feta.**

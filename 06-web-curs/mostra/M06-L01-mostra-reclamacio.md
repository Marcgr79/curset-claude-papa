---
modul: M06
leccio: L01
titol: "[MOSTRA] Respondre una reclamació per pujada de preu"
durada_min: 15
nivell: intermedi
objectius:
  - Respondre amb fermesa i empatia una queixa per preu
  - Fer servir Claude per preparar arguments
material: [05-material-practica/mails/reclamacio-pujada-preu.txt, 05-material-practica/excels/llista-preus.xlsx]
---

# [MOSTRA] Respondre una reclamació per pujada de preu

:::perque
Cada gener arriben les queixes per la pujada de preus. Una resposta ben feta **manté el client i el marge**. Claude t'ajuda a trobar el to just en 2 minuts.
:::

## El cas

El client *Polimers Iberia* et diu que la pujada del 8% és "inacceptable". Tens tres arguments:

- Energia: **+22%** a la planta.
- Matèria primera (propilè) a l'alça.
  - Indexació pactada al contracte.
  - Revisió trimestral.
- Logística: nous costos de transport.

| Concepte | 2025 | 2026 |
|---|---|---|
| Preu €/t | 1.250 | 1.350 |
| Marge | 14% | 13% |

Copia aquest prompt:

:::prompt
Ets un comercial sènior d'una química. Un client, [NOM DEL CLIENT], es queixa d'una pujada de preu del [X]%.
Escriu una resposta ferma però empàtica, de màxim 8 línies, en castellà.
Arguments: cost de l'energia, matèries primeres i logística.
Proposa una trucada aquesta setmana.
:::

:::exercici
1. Obre el fil de mails de pràctica `05-material-practica/mails/reclamacio-pujada-preu.txt`.
2. Enganxa'l a Claude amb el prompt de dalt.
3. Demana-li **una versió més curta** i **una en anglès**.

[CAPTURA: conversa amb la resposta de Claude]
:::

:::consell
Demana a Claude: *"Quines objeccions em pot posar el client i com les responc?"*. Així vas preparat a la trucada. Més info a https://support.claude.com.
:::

:::compte
No enganxis mai el **preu real** del client. Fes servir preus indexats (100 = preu actual).
:::

:::quiz
P: Què NO hauries d'enganxar a Claude des d'un compte personal?
- [ ] Un mail amb noms inventats
- [x] La llista de preus real d'un client amb el seu nom
- [ ] Un esborrany sense dades sensibles
Explicació: Les dades confidencials de clients no han de sortir dels sistemes de l'empresa. Anonimitza sempre.
:::

:::quiz
P: Si la resposta és massa llarga, què fas?
- [x] Li dius "més curt, màxim 5 línies"
- [ ] Comences una conversa nova
Explicació: Iterar dins la mateixa conversa és el més ràpid.
:::

## Victòria

Tens una resposta professional llesta per enviar.

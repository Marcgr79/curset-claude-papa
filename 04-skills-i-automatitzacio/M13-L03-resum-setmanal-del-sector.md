---
modul: M13
leccio: L03
titol: Resum setmanal de preus i notícies del sector
durada_min: 17
nivell: intermedi
objectius:
  - Programar un resum setmanal de matèries primeres, energia, divises i notícies
  - Exigir fonts i dates per poder verificar les xifres
  - Fer servir el resum per argumentar preus amb clients
material: []
---

# Resum setmanal de preus i notícies del sector

:::perque
Quan un client et pregunta "per què pugeu un 8%?", el que guanya la conversa són els arguments concrets: el gas ha pujat, el propilè també, l'euro ha baixat contra el dòlar. Amb aquesta tasca, cada divendres tens la foto de la setmana, amb fonts, sense haver de buscar res.
:::

## Pas 1 — Crea la tasca (8 minuts)

1. **Scheduled > New task > Create with Claude**.
2. Enganxa aquest prompt (adapta les matèries primeres als teus productes):

:::prompt
Cada divendres a les 16:00 (hora de Madrid) prepara'm el "Resum del sector" de la setmana, en català, per a un comercial de productes químics que ven a Espanya, Portugal, França, Alemanya i Escandinàvia. Fes servir la cerca web.

1. ENERGIA I DIVISES: evolució aquesta setmana del gas natural a Europa (TTF), del Brent i del canvi EUR/USD. Valor aproximat i tendència (puja/baixa/estable).
2. MATÈRIES PRIMERES: notícies o tendències de preu d'aquesta setmana per a propilè, etilè, acrilats, plastificants, epoxi, diòxid de titani i sosa càustica a Europa. Si no trobes dades d'algun, digues-ho, no t'ho inventis.
3. NOTÍCIES: 5 notícies de la setmana rellevants per a la indústria química europea (regulació REACH, sostenibilitat, tancaments o ampliacions de plantes, logística, demanda de pintures, plàstics i construcció). Una línia per notícia.
4. ARGUMENT DE LA SETMANA: 3 frases que podria fer servir amb un client per explicar la situació de preus.

Per a cada xifra i cada notícia: font amb enllaç i data. Màxim una pàgina i mitja.
:::

3. Respon les preguntes de Claude i clica **Schedule**.
4. **Executa-la ara** per veure el primer resum.

[CAPTURA: resultat del "Resum del sector" amb les seccions i els enllaços a les fonts]

## Pas 2 — Verifica (5 minuts)

:::compte
Els preus de matèries primeres són dades on Claude **es pot equivocar**: pot trobar una xifra antiga, confondre unitats (tona/lliura, €/$) o barrejar regions. Per això el prompt demana **font i data** per a cada xifra. Abans de fer servir un número amb un client, **clica l'enllaç i comprova'l**. Si la teva empresa té un servei d'informació de preus (ICIS, Platts o similar), la xifra bona és aquella.
:::

Tria **dues xifres** del resum i comprova-les obrint l'enllaç. Si alguna no quadra, afegeix al prompt de la tasca una frase com: "Fes servir només fonts de menys de 7 dies. Si una dada és més antiga, marca-la amb [ANTIGA]".

## Pas 3 — Fes-lo servir (4 minuts)

Un resum que no fas servir no val res. Dues idees:

- **Abans d'una visita**: obre el resum del divendres i enganxa'l a la conversa on prepares la visita (amb la skill **visita-client** del M12): "Fes servir aquest resum del sector per a l'apartat de context de mercat".
- **Per respondre una queixa de preu**: "Amb aquest resum, dona'm 3 arguments per justificar la pujada del DOTP davant l'Ana Ruiz" (i després la skill **resposta-reclamacio** fa la resta).

:::prompt
Aquí tens el resum del sector d'aquesta setmana: [ENGANXA'L]. Fes-me un paràgraf de 5 línies, en castellà, per explicar a un client per què els preus dels plastificants pugen l'any vinent. To professional, sense alarmar, i sense donar xifres que no estiguin a les fonts.
:::

:::exercici
1. Crea la tasca **"Resum del sector"** amb el prompt del Pas 1, adaptant la llista de matèries primeres als teus productes reals.
2. Executa-la a mà i comprova 2 xifres amb les fonts.
3. Si cal, ajusta el prompt (fonts recents, menys notícies, un altre idioma).
4. Fes servir el resum per escriure el paràgraf per a un client (prompt del Pas 3).
:::

## Mini-test

:::quiz
P: El resum diu que el TiO2 ha pujat un 12% aquesta setmana. Què fas abans de dir-ho a un client?
- [ ] Ho dic, Claude ho ha buscat a internet
- [x] Obro la font, comprovo la xifra i la data
- [ ] Ho arrodoneixo al 10% per si de cas
Explicació: Les xifres de mercat s'han de verificar sempre a la font. Per això demanem enllaç i data per a cada dada.
:::

:::quiz
P: Per què el prompt diu "Si no trobes dades d'algun, digues-ho, no t'ho inventis"?
- [x] Perquè així Claude no omple el buit amb una xifra inventada
- [ ] Perquè el prompt sigui més llarg
- [ ] No cal, Claude mai s'inventa res
Explicació: És una de les maneres més efectives de reduir les al·lucinacions: donar-li permís per dir "no ho sé".
:::

:::quiz
P: Quin és el millor dia i hora per a aquest resum?
- [ ] Diumenge a les 3 de la matinada
- [x] Divendres a la tarda, per tenir la foto de la setmana i preparar la següent
- [ ] Cada hora, per estar sempre al dia
Explicació: Un resum setmanal a final de setmana és útil i no gasta ús innecessari. Executar-lo cada hora seria soroll i consum.
:::

## Victòria

Cada divendres tindràs la foto del mercat amb fonts. Seràs el comercial que arriba a la reunió amb les dades de la setmana.

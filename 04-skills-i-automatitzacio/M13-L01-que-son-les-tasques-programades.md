---
modul: M13
leccio: L01
titol: Què són les tasques programades
durada_min: 12
nivell: intermedi
objectius:
  - Entendre què és una tasca programada i quan s'executa
  - Saber si cal tenir l'ordinador encès
  - Crear una primera tasca de prova i executar-la a mà
material: []
---

# Què són les tasques programades

:::perque
Un bon assistent no espera que li diguis les coses cada dia: sap que el dilluns vols l'agenda i el divendres el resum de preus. Amb les tasques programades, Claude fa aquesta feina sol, cada setmana, i tu només has de llegir el resultat. Ideal per a algú que viatja.
:::

## La idea

Una tasca programada són **tres coses**:

1. **Què ha de fer** → un prompt, com els que ja saps escriure.
2. **Cada quan** → cada hora, cada dia, cada setmana, de dilluns a divendres, o només quan tu la llancis a mà.
3. **Amb què** → la cerca web o, si cal, connectors (correu, calendari). En aquest curs les farem **sense connectors de l'empresa**: fas servir un compte personal en un portàtil corporatiu.

Claude l'executa sola a l'hora indicada i deixa el resultat guardat perquè el llegeixis quan vulguis, a l'ordinador o al mòbil.

## Cal tenir l'ordinador encès?

**Normalment no.** Les tasques programades s'executen **al núvol**, als servidors de Claude. Funcionen encara que el portàtil estigui tancat dins la maleta o l'app de Claude estigui tancada.

**Excepció:** si una tasca treballa amb una **carpeta del teu portàtil** (opció "Require this computer"), necessita l'ordinador **encès, despert i amb l'app de Claude oberta**. Amb un compte personal és possible que aquesta opció ni tan sols t'aparegui: la documentació l'ofereix sobretot a comptes d'empresa. Per a tu, les tasques sempre aniran al núvol.

:::consell
Per a les tasques d'aquest mòdul **no farem servir carpetes del portàtil**. Així funcionen sempre, encara que siguis en un avió.
:::

## On són

A l'app d'escriptori, a la barra lateral esquerra, clica **Scheduled** (Programades). Si al portàtil de l'empresa no tens l'app (o Cowork) perquè IT no ho ha autoritzat, entra a **claude.ai** al navegador: també hi trobaràs **Scheduled** (o ves directament a claude.ai/scheduled-task). Les tasques corren al núvol igualment. Hi veuràs totes les teves tasques, les properes execucions i les anteriors.

[CAPTURA: barra lateral de l'app de Claude amb l'opció "Scheduled" destacada]

Hi ha dues maneres de crear-ne una:

- **Create with Claude**: li expliques què vols amb paraules teves, et fa alguna pregunta i al final cliques **Schedule**. És la més fàcil.
- **Set up manually**: omples tu un formulari (nom, prompt, freqüència...).

També pots escriure **/schedule** dins d'una tasca de Cowork i descriure què vols.

## Prova-ho ara: la teva primera tasca (8 minuts)

Farem una tasca senzilla, sense connectors, per perdre la por.

1. Clica **Scheduled** a la barra lateral.
2. Clica **New task** (a dalt a la dreta) i tria **Create with Claude**.
3. Enganxa aquest text:

:::prompt
Cada dia de dilluns a divendres a les 7:30 vull un missatge curt de bon dia amb: 1) el temps previst avui a Barcelona i a la ciutat on dormo més sovint (Madrid), 2) una frase motivadora per a un comercial, 3) un consell pràctic de 2 línies per fer servir millor Claude a la feina. Màxim 10 línies, en català.
:::

4. Respon les preguntes que et faci Claude (zona horària, si ho vols en català...).
5. Revisa el resum (nom, freqüència, instruccions) i clica **Schedule**.

[CAPTURA: resum de la tasca nova amb el botó "Schedule"]

6. Ara no esperis a demà: obre la tasca a **Scheduled** i busca l'opció per **executar-la ara** (run on demand). En un minut tindràs el primer resultat.

[CAPTURA: pàgina d'una tasca programada amb el botó per executar-la ara]

:::compte
Cada execució d'una tasca gasta part del teu límit d'ús de Claude, com si li haguessis escrit tu. Amb 2 o 3 tasques setmanals no notaràs res, però no en programis 20 que s'executin cada hora.
:::

:::exercici
1. Crea la tasca de prova "bon dia" amb **Create with Claude**.
2. Executa-la a mà i llegeix el resultat.
3. Obre l'app de Claude al **mòbil** i busca el resultat (barra lateral o secció de Cowork/Scheduled). [CAPTURA: resultat d'una tasca programada a l'app del mòbil]
4. Si et resulta útil, deixa-la. Si no, **pausa-la** des de la pàgina de la tasca (ho veurem amb detall a la L04).
:::

## Mini-test

:::quiz
P: Has programat una tasca que fa una cerca web cada dilluns a les 7:00. Dilluns ets en un avió amb el portàtil apagat. Què passa?
- [x] S'executa igualment, perquè s'executa al núvol
- [ ] No s'executa fins que encenguis el portàtil
- [ ] S'executa al mòbil
Explicació: Les tasques programades s'executen al núvol. Només necessiten l'ordinador encès si treballen amb una carpeta local.
:::

:::quiz
P: Quan cal tenir l'ordinador encès i l'app oberta?
- [ ] Sempre
- [x] Quan la tasca treballa amb una carpeta del portàtil
- [ ] Quan la tasca fa servir la cerca web
Explicació: Només les tasques lligades a fitxers del teu ordinador necessiten que estigui encès i amb Claude obert.
:::

:::quiz
P: Quin pla de Claude necessites per a les tasques programades?
- [ ] El gratuït n'hi ha prou
- [x] Un pla de pagament (Pro o superior)
- [ ] Només Enterprise
Explicació: Les tasques programades estan disponibles a tots els plans de pagament, Pro inclòs.
:::

## Victòria

Has creat la teva primera tasca automàtica. A partir d'ara, Claude treballa per tu encara que no li diguis res.

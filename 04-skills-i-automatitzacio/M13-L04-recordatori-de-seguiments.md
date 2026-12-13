---
modul: M13
leccio: L04
titol: Recordatori de seguiments i gestió de les tasques
durada_min: 18
nivell: intermedi
objectius:
  - Programar un recordatori setmanal de seguiments de clients
  - Editar, pausar, reprendre i esborrar tasques programades
  - Revisar l'historial d'execucions
material: []
---

# Recordatori de seguiments i gestió de les tasques

:::perque
Les vendes es perden als seguiments: l'oferta que vas enviar i ningú va contestar, la mostra que ningú va provar, el client que va dir "parlem-ne d'aquí a un mes". Un recordatori setmanal fa que no se t'escapi cap client.
:::

## La versió principal: una llista que portes tu (10 minuts)

Com que fas servir el teu compte personal al portàtil de l'empresa, **no connectarem el correu corporatiu**. En lloc d'això, poses la llista de seguiments **dins de la mateixa tasca** i l'actualitzes quan canviï. És com un post-it que Claude llegeix cada setmana, i funciona al núvol encara que el portàtil estigui apagat.

1. **Scheduled > New task > Set up manually** (a l'app o a **claude.ai** al navegador).
2. Omple el formulari:
   - **Nom**: Seguiments pendents
   - **Prompt**: el text de sota
   - **Freqüència**: setmanal (dimecres)
   - **Carpeta**: deixa-la buida (així s'executa al núvol, amb l'ordinador apagat)
3. Clica **Save**.

[CAPTURA: formulari "Create scheduled task" amb nom, prompt, freqüència i carpeta buida]

:::prompt
Ets el meu assistent de seguiments. Avui és dimecres. Aquesta és la meva llista de seguiments oberts (client | tema | data de l'últim contacte | proper pas):

- Polimers Iberia (Ana Ruiz) | resposta a la pujada de preus 2027 | 2 de desembre | trucar per tancar volum anual
- Cosmètica Pirineu (Pilar Lasheras) | oferta de glicerina | 25 de novembre | confirmar si l'han rebut
- Pintures Mediterrània (Vicent Esteve) | mostra de Vallfoam S-10 | 20 de novembre | preguntar pels resultats de la prova
- Nordhavn Plastics (Lars Thygesen) | renovació de contracte DOTP | 5 de desembre | enviar proposta revisada

Fes-me: 1) la llista ordenada per urgència (més dies sense contacte primer), 2) per a cada un, un mail de seguiment de 3 línies en l'idioma del client (castellà per a clients d'Espanya, anglès per a Nordhavn), 3) una frase final dient quins porten més de 14 dies sense contacte.
:::

:::consell
Quan tanquis o afegeixis un seguiment, obre la tasca i edita la llista del prompt. Són 30 segons. Ho pots fer des del mòbil a l'aeroport.
:::

:::compte
La llista queda guardada al teu compte personal. Els clients de l'exemple són inventats. Per a la teva llista real, fes servir **codis** ("Client A — pintures, València") com vas aprendre al M3, tret que la política de l'empresa et deixi posar-hi noms. **Mai preus, condicions ni dades de contacte** en aquesta llista.
:::

## Ampliació: amb el correu, només si IT ho autoritza

Si algun dia **IT t'autoritza per escrit** a connectar el correu de feina, o l'empresa et dona un **compte de Claude d'empresa**, Claude podria buscar ell mateix els mails que esperen resposta. Fins aleshores, **no ho facis**. Per si arriba el moment, aquest seria el prompt:

:::prompt
Cada dimecres a les 8:00 (hora de Madrid) revisa el meu correu i fes-me la llista de "Seguiments pendents", en català:

1. Mails que he enviat jo a clients en els últims 30 dies amb una oferta, una mostra o una proposta, i que no tenen resposta des de fa més de 7 dies.
2. Mails on jo vaig prometre fer alguna cosa ("et dic algo", "t'envio", "et truco") i no consta que ho hagi fet.

Per a cada un: client, contacte, tema, data, i una proposta de mail de seguiment de 3 línies en l'idioma del client. Ordena per antiguitat. No enviïs res: només prepara la llista i els esborranys.
:::


## Gestionar les teves tasques (5 minuts)

Totes les tasques són a **Scheduled**. Clica'n una i hi podràs:

| Vull... | Què faig |
|---|---|
| Veure què ha fet | Revisar les **execucions anteriors** (past runs) i obrir-ne el resultat |
| Canviar les instruccions o l'hora | **Editar** les instruccions, la freqüència o el mode d'aprovació |
| Aturar-la uns dies (vacances) | **Pausar**, i després **Resume** per reprendre-la |
| Provar-la ara | **Executar-la a mà** (run on demand) |
| Eliminar-la | **Delete** |

[CAPTURA: pàgina d'una tasca programada amb les opcions d'editar, pausar, executar i esborrar]

:::consell
**Mode d'aprovació**: quan crees o edites una tasca, pots triar si Claude ha de demanar-te permís abans de fer certes accions. Per a tasques que només llegeixen i resumeixen, com les d'aquest mòdul, el mode per defecte ja va bé. Si algun dia programes una tasca que **envia o modifica** coses, tria el mode que et demani confirmació.
:::

:::exercici
1. Crea la tasca **"Seguiments pendents"** amb la versió principal (la llista dins el prompt).
2. Executa-la a mà i revisa els esborranys de mail: ajusta'n un i envia'l tu (si és un cas real).
3. Ves a **Scheduled** i comprova que tens el **brief del dilluns**, el **resum del sector** i els **seguiments**.
4. **Pausa** la tasca de prova "bon dia" de la L01 (o esborra-la si no la fas servir).
5. Canvia l'hora d'una de les tasques (per exemple, el brief a les 6:30 si el dilluns agafes un avió d'hora).
:::

## Mini-test

:::quiz
P: Vas de vacances 2 setmanes. Què fas amb les tasques?
- [ ] Les esborro i les torno a crear a la tornada
- [x] Les pauso i les reprenc a la tornada
- [ ] No faig res, ja s'aturaran soles
Explicació: Pausar-les manté tota la configuració i no gasta ús mentre no les necessites.
:::

:::quiz
P: Amb la versió principal, on poses la llista de seguiments?
- [ ] En un Excel del portàtil
- [x] Dins del prompt de la tasca, i l'actualitzes editant-la
- [ ] En un mail a tu mateix
Explicació: Així la tasca funciona al núvol, sense dependre de l'ordinador ni del correu de l'empresa.
:::

:::quiz
P: Vols afegir a la llista un seguiment real d'un client. Com l'escrius?
- [ ] Amb el nom del client, el contacte i el preu ofert
- [x] Amb un codi ("Client C — tractament d'aigües, Bilbao") i el tema, sense preus
- [ ] No es pot posar res real
Explicació: La llista queda al teu compte personal: codis i temes sí, preus i dades de contacte no.
:::

:::quiz
P: Una tasca t'ha preparat 4 esborranys de mail de seguiment. Qui els envia?
- [x] Tu, després de revisar-los
- [ ] Claude, automàticament
- [ ] Ningú, només són d'exemple
Explicació: Les tasques d'aquest mòdul només preparen. Tu revises i envies: el control és teu.
:::

## Victòria

Tens **3 tasques treballant per tu cada setmana**: el brief del dilluns, el resum del sector i els seguiments. **Mòdul 13 completat.**

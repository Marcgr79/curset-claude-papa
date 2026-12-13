---
modul: M14
leccio: L03
titol: Control remot des del mòbil
durada_min: 15
nivell: avancat
objectius:
  - Connectar una sessió de Claude Code del portàtil al mòbil
  - Seguir i guiar una feina des del mòbil
  - Saber què ha passat amb Dispatch i quines alternatives hi ha
material: []
---

# Control remot des del mòbil

:::perque
Deixes el portàtil a l'hotel treballant en l'informe de vendes i baixes a sopar amb un client. Amb el control remot veus des del mòbil com va, respons si Claude et pregunta alguna cosa i, quan acaba, ho saps. El portàtil fa la feina, tu tens el control a la butxaca.
:::

## Com funciona

**Remote Control** connecta una sessió de Claude Code que corre **al teu portàtil** amb l'app de Claude del **mòbil**. La feina i els fitxers continuen al portàtil: el mòbil només és el "comandament".

Condicions:
- El portàtil ha d'estar **encès** i amb l'**app de Claude oberta**. Si s'adorm, la connexió es recupera quan es desperta.
- El mateix compte de Claude al portàtil i al mòbil.
- Pla Pro o superior.
- Si vas fer el M14 al **portàtil de casa** (pla B), el control remot funciona igual: el que ha d'estar encès és l'ordinador on corre la sessió.

## Pas 1 — Activa el control remot al portàtil (3 minuts)

Dins una sessió **Local** de la pestanya **Code** (per exemple, la de la L02), escriu a la caixa de text:

:::prompt
/remote-control
:::

La sessió quedarà connectada.

[CAPTURA: sessió de Code amb el control remot activat]

Si vols que **totes** les sessions noves es connectin soles, activa **Settings > Code > Connect new sessions to Remote Control**.

Per desconnectar-la, torna a escriure `/remote-control`. (Si la sessió es va connectar sola per l'opció de Settings, et sortirà un missatge amb el botó **Turn off**.)

## Pas 2 — Obre-la al mòbil (3 minuts)

1. Obre l'**app de Claude** al mòbil.
2. Toca **Code** al menú de navegació.
3. Veuràs la sessió del portàtil amb una **icona d'ordinador i un punt verd**. Toca-la.

[CAPTURA: app de Claude al mòbil, secció Code, amb una sessió remota marcada amb l'ordinador i el punt verd]

Ara pots escriure-hi com si fossis davant del portàtil: demanar canvis, respondre preguntes, aprovar permisos.

:::consell
Amb el control remot actiu, Claude et pot enviar **notificacions** al mòbil quan acaba una feina o necessita que decideixis alguna cosa. Accepta les notificacions de l'app de Claude al mòbil. Si no te n'arriben, no passa res: obre de tant en tant la secció **Code** del mòbil per veure com va.
:::

:::compte
Des del mòbil, **llegeix bé cada permís** abans d'aprovar-lo, igual que a l'ordinador. A la pantalla petita és fàcil aprovar sense mirar. Si dubtes, espera a ser davant del portàtil.
:::

## I Dispatch?

Potser has llegit sobre **Dispatch**, una funció per enviar feina al portàtil des del mòbil. **Dispatch s'ha retirat.** El control remot de Claude Code (aquesta lliçó) **no** s'ha vist afectat. Per a la resta de casos, tens alternatives:

| Vull... | Fes servir |
|---|---|
| Que una feina es faci sola cada setmana | **Tasques programades** (M13), que corren al núvol |
| Encarregar una tasca llarga i que continuï encara que tanqui el portàtil | **Cowork** (M11), que treballa al núvol |
| Seguir des del mòbil una feina de Claude Code al portàtil | **Remote Control** (aquesta lliçó) |

:::exercici
1. Obre la sessió de Code de la L02 (`informe-vendes`).
2. Activa el control remot amb `/remote-control`.
3. Al mòbil, obre **Code** i troba la sessió.
4. Des del mòbil, demana: "Afegeix al resum un full 'Per producte' amb els kg venuts de cada producte per mes, i després executa l'eina."
5. Aprova els permisos des del mòbil (llegint-los!) i comprova al portàtil que s'ha creat el full nou.
6. Desconnecta el control remot amb `/remote-control`.
:::

## Mini-test

:::quiz
P: Ets a sopar i el portàtil és a l'hotel, apagat. Pots seguir la sessió de Claude Code des del mòbil?
- [ ] Sí, sempre
- [x] No, el portàtil ha d'estar encès i amb l'app de Claude oberta
- [ ] Només si tens el pla Max
Explicació: Amb Remote Control la feina passa al portàtil. Si està apagat, no hi ha res a controlar.
:::

:::quiz
P: Vols que cada divendres Claude et prepari un resum de notícies encara que tinguis el portàtil apagat. Què fas servir?
- [ ] Remote Control
- [ ] Dispatch
- [x] Una tasca programada (M13)
Explicació: Les tasques programades corren al núvol i no depenen del portàtil. Dispatch ja no existeix.
:::

:::quiz
P: Com actives el control remot en una sessió de la pestanya Code?
- [x] Escrivint /remote-control a la caixa de text
- [ ] Trucant al portàtil des del mòbil
- [ ] Instal·lant una app a part
Explicació: L'ordre /remote-control connecta la sessió amb el mòbil. També ho pots activar per defecte a Settings > Code.
:::

## Victòria

Pots deixar el portàtil treballant i portar el control a la butxaca. **Mòdul 14 completat.**

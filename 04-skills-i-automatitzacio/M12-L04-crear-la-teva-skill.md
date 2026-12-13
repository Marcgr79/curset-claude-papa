---
modul: M12
leccio: L04
titol: Crea la teva pròpia skill conversant amb Claude
durada_min: 15
nivell: intermedi
objectius:
  - Crear una skill nova explicant-la amb paraules teves
  - Entendre les dues parts d'una skill: nom/descripció i instruccions
  - Instal·lar la skill que has creat
material: []
---

# Crea la teva pròpia skill conversant amb Claude

:::perque
Les 4 skills del curs són un bon començament, però la gràcia és que Claude faci les coses **com les fas tu**. A la L01 vas apuntar una rutina teva. Avui la converteixes en una skill, sense escriure codi: tu expliques, Claude escriu.
:::

## Com és una skill per dins (2 minuts de teoria)

Una skill és una carpeta amb un document principal anomenat `SKILL.md`. Aquest document té dues parts:

1. **La targeta d'identitat** (a dalt de tot):
   - `name`: el nom, en minúscules i amb guions. Ex.: `seguiment-mostres`.
   - `description`: una o dues frases que diuen **què fa i quan s'ha de fer servir**. És la part més important: Claude només llegeix això per decidir si l'obre o no.
2. **Les instruccions**: els passos, el format, el to, exemples. Com el full que deixaries al becari.

A més, la carpeta pot tenir plantilles (un Word o un Excel model, per exemple) o exemples de resultats bons.

No cal que ho escriguis tu: Claude sap crear skills conversant amb tu. Entre les skills d'Anthropic que veuràs a **Customize > Skills** n'hi pot haver una anomenada **skill-creator**, pensada justament per a això. Si no hi és, no passa res: Claude ho fa igualment.

## Pas 1 — Explica-li la teva rutina (8 minuts)

Agafa la rutina que vas apuntar a la L01. Si no en tens cap, fes servir aquesta: **"Seguiment de mostres"**: quan envies una mostra de producte a un client, cal fer-ne el seguiment a les 2 setmanes.

Obre una conversa nova i enganxa:

:::prompt
Ajuda'm a crear una skill nova (si tens la skill skill-creator, fes-la servir). Soc comercial de productes químics. La rutina és: [ESCRIU AQUÍ LA TEVA RUTINA AMB 3-5 FRASES: quan la fas, què necessites, quins passos segueixes, com ha de quedar el resultat]. Fes-me les preguntes que necessitis, una per una, abans d'escriure res. La skill ha de funcionar en català, castellà i anglès segons l'idioma del client. Al final, empaqueta-la en un fitxer .zip llest per pujar a Customize > Skills.
:::

Exemple de com omplir-ho per a les mostres:

> Quan envio una mostra a un client (p. ex. Vallfoam S-10 a Pintures Mediterrània), al cap de 2 setmanes he de fer el seguiment. Necessito: client, contacte, producte, data d'enviament i per a què la volien provar. Vull que em prepari un mail de seguiment curt preguntant pels resultats de la prova, 3 preguntes tècniques per fer per telèfon i una línia per apuntar al meu registre de mostres.

Claude et farà preguntes (quin to, quina llargada, què fer si falten dades...). Respon-les com si fos el becari el primer dia.

:::consell
Les millors skills surten d'un **exemple real**. Si tens un mail o un informe que t'ha quedat molt bé, enganxa'l (anonimitzat) i digues-li: "Vull que el resultat s'assembli a això".
:::

## Pas 2 — Revisa la descripció (2 minuts)

Abans que Claude empaqueti la skill, demana-li:

:::prompt
Ensenya'm el name i la description de la skill. La description ha de tenir menys de 200 caràcters i incloure les paraules que jo faria servir per demanar aquesta tasca (per exemple "seguiment", "mostra", "prova").
:::

Llegeix-la i pregunta't: "Si jo fos Claude i llegís només aquesta frase, sabria quan l'he de fer servir?". Si no, demana-li que la millori.

## Pas 3 — Descarrega-la i instal·la-la (3 minuts)

1. Claude et donarà un fitxer `.zip` (o `.skill`). Clica'l i **Download** (Descarregar). Normalment va a la carpeta **Baixades**.
2. Ves a **Customize > Skills > + > Upload a skill** i puja el fitxer, igual que a la L02.
3. Comprova que l'interruptor està activat.

[CAPTURA: fitxer .zip de la skill nova a la conversa amb el botó de descàrrega]

:::consell
En algunes versions de l'app, Claude et pot oferir un botó per desar la skill directament al teu compte, sense descarregar res. Si el veus, fes-lo servir: és el mateix.
:::

:::compte
A l'app per a Mac hi ha una opció per "gravar" la pantalla mentre fas una tasca i que Claude en creï una skill (**Record a skill**). **No està disponible a Windows**. Tu ho faràs sempre conversant, que funciona igual de bé.
:::

:::exercici
1. Crea la teva skill amb el prompt del Pas 1 (la teva rutina o la de mostres).
2. Revisa'n la descripció (Pas 2).
3. Instal·la-la (Pas 3).
4. Obre una **conversa nova** i demana la tasca **sense dir el nom de la skill**. Per a les mostres: "Fa dues setmanes vaig enviar una mostra de Vallfoam S-10 al Vicent Esteve de Pintures Mediterrània per provar-la en una pintura plàstica. Fes-me el seguiment."
5. Comprova que Claude ha fet servir la teva skill. Si no, no passa res: ho arreglem a la lliçó següent.
:::

## Mini-test

:::quiz
P: Quina és la part de la skill que Claude llegeix per decidir si l'ha de fer servir?
- [ ] Les instruccions completes
- [x] La descripció (description)
- [ ] El nom del fitxer .zip
Explicació: Claude només mira el nom i la descripció de totes les skills activades. Si una encaixa, aleshores llegeix les instruccions completes.
:::

:::quiz
P: Quina descripció funcionarà millor?
- [ ] "Skill útil per a la feina"
- [x] "Prepara el seguiment d'una mostra enviada a un client: mail, preguntes tècniques i registre. Fes-la servir quan parli de seguiment de mostres o proves de producte."
- [ ] "Mostres"
Explicació: Una bona descripció diu què fa i quan s'ha de fer servir, amb les paraules que tu faries servir.
:::

:::quiz
P: Ets a Windows. Com crees una skill nova?
- [ ] Amb "Record a skill", gravant la pantalla
- [x] Conversant amb Claude i pujant el .zip que et dona
- [ ] No es pot, només a Mac
Explicació: La gravació és només per a Mac, però crear-la conversant funciona a tot arreu.
:::

## Victòria

Ja tens una skill **feta per tu**, amb la teva manera de treballar. Això és el que separa algú que "fa servir Claude" d'algú que l'ha fet seu.

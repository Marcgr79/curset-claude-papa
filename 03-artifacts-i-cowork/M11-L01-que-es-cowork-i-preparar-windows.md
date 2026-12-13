---
modul: M11
leccio: L01
titol: Què és Cowork i com preparar el portàtil Windows
durada_min: 20
nivell: avancat
objectius:
  - Entendre la diferència entre Chat i Cowork
  - Comprovar que el portàtil compleix els requisits
  - Instal·lar l'app d'escriptori i obrir la primera tasca de Cowork
material: []
---

# Què és Cowork i com preparar el portàtil Windows

:::perque
Dediques hores a feines mecàniques: ajuntar Excels, reanomenar fitxers, preparar el resum del mes. Cowork és Claude fent aquestes feines de principi a fi amb els teus fitxers, mentre tu et dediques als clients. Avui deixem el portàtil a punt.
:::

## Chat o Cowork? (2 minuts)

| | **Chat** | **Cowork** |
|---|---|---|
| Què fa | Respon i crea textos, artifacts, fitxers | Executa encàrrecs de diversos passos |
| Fitxers | Els puges tu un per un | Treballa dins les carpetes que li dones |
| Durada | Segons | De minuts a molta estona |
| Tu | Converses | Encarregues, revises el pla i aproves |

Exemple: "Resumeix-me aquest Excel" → **Chat**. "Agafa els 3 Excels de vendes de la carpeta, fes-ne un informe amb gràfics i desa'l com a Word" → **Cowork**.

## Pas 0 — Parla amb IT (5 minuts, i esperar resposta)

El teu portàtil és el de l'empresa. Instal·lar l'app de Claude amb Cowork necessita **permisos d'administrador** i activar la **virtualització** de Windows, i probablement no ho pots fer tu sol. Encara que poguessis, **no instal·lis res sense el vistiplau d'IT**: és el seu portàtil i la seva política mana.

Demana a Claude (al xat normal, a claude.ai) que t'ajudi a escriure el mail:

:::prompt
Escriu-me un mail curt i professional per al departament d'IT de la meva empresa, en castellà. Vull demanar:
1. Si puc instal·lar l'app d'escriptori de Claude (Anthropic) al portàtil de l'empresa, amb la funció Cowork, que necessita la "Plataforma de màquina virtual" de Windows i permisos d'administrador per instal·lar-se.
2. Si puc instal·lar l'extensió de Chrome "Claude in Chrome".
3. Quina és la política de l'empresa sobre fer servir eines d'IA amb un compte personal, i si l'empresa té o preveu tenir comptes de Claude d'empresa (Team o Enterprise).
Deixa clar que de moment només ho faré servir amb material fictici d'un curs de formació, sense dades de l'empresa, ni carpetes de xarxa, ni OneDrive, ni el correu corporatiu. To col·laboratiu, que vegin que vull fer les coses bé.
:::

Llegeix el mail, retoca'l si cal i envia'l **tu** des del teu correu de feina.

:::consell
Mentre esperes la resposta, fes servir el **Pla B** de l'índex del mòdul: el portàtil de casa amb els fitxers ficticis, o Cowork a claude.ai al navegador pujant-hi els fitxers de pràctica. I si IT et proposa un compte de Claude d'empresa, accepta: és la manera de poder fer servir aquestes eines amb fitxers de feina de veritat.
:::

## Pas 1 — Comprova els requisits del portàtil (5 minuts)

Cowork funciona a Windows amb l'app d'escriptori de Claude. Necessites:

- **Windows 10 actualitzat (versió 2004 o posterior) o Windows 11.** No funciona en ordinadors en "mode S".
- **Virtualització activada.** Cowork fa servir una funció de Windows anomenada **Plataforma de màquina virtual** (Virtual Machine Platform).
- **Memòria i espai**: es recomanen 8 GB de RAM i uns 20 GB lliures al disc. Amb menys, funciona però va lent.
- **Permís d'administrador** per instal·lar-lo. Sense, l'app de Claude s'instal·la però Cowork no hi és.

Per comprovar la memòria i la versió: tecla **Windows** → escriu **Informació del sistema** → obre-la. Mira "Versió" i "Memòria física instal·lada (RAM)".

[CAPTURA: finestra Informació del sistema de Windows amb la versió i la RAM marcades]

:::consell
Al portàtil de l'empresa, activar la **Plataforma de màquina virtual** i instal·lar l'app ho ha de fer (o autoritzar) **IT**: tu només comprova la versió i la RAM i passa-los aquestes dades. Al portàtil de casa sí que ho pots fer tu: tecla **Windows** → escriu **Activa o desactiva les característiques del Windows** → marca **Plataforma de màquina virtual** → **D'acord** → reinicia. Normalment l'instal·lador de Claude ja t'avisa si falta alguna cosa.
:::

## Pas 2 — Instal·la (o actualitza) l'app d'escriptori (3 minuts)

0. **Al portàtil de l'empresa, només si IT t'ha donat el vistiplau** (o ho fa IT per tu). Si no, fes aquest pas al portàtil de casa.
1. Ves a **claude.com/download** i descarrega **Claude per a Windows**.
2. Obre el fitxer descarregat i segueix els passos. Inicia sessió amb el teu compte personal.
3. Si ja la tenies (mòdul M1), assegura't que està actualitzada: menú de l'app → **Check for updates** (Buscar actualitzacions).

## Pas 3 — Obre la teva primera tasca (5 minuts)

La interfície de Claude està canviant i pots trobar-te una d'aquestes dues opcions:

- **A la caixa de text hi veus "Chat" i "Cowork"**: clica **Cowork**.
- **No hi veus aquestes opcions**: tens la interfície nova, on Chat i Cowork estan junts. Escriu directament l'encàrrec i Claude decideix com fer-lo.

[CAPTURA: caixa de text de l'app d'escriptori amb el selector Chat / Cowork]

Prova amb un encàrrec que no toca cap fitxer:

:::prompt
Prepara'm una llista de verificació per a la visita de demà a una planta de detergents: què revisar abans de sortir (documents, mostres, fitxes de seguretat), preguntes per al responsable de compres i per al de producció, i què anotar després. Desa-la com a document Word amb el nom "Checklist visita planta.docx".
:::

Observa com treballa: primer et mostra **què farà** (el pla), després ho fa i al final et deixa el fitxer per descarregar o obrir.

:::compte
Cowork és més potent que el xat, però també **gasta més ús** del teu pla. Agrupa feines relacionades en una sola tasca i fes servir el Chat normal per a preguntes ràpides. Pots veure quant n'has gastat a **Settings → Usage** (Configuració → Ús).
:::

:::exercici
0. Envia el mail a IT (Pas 0). Fins que no responguin, fes l'exercici al portàtil de casa o amb Cowork a claude.ai.
1. Comprova la versió de Windows i la RAM del portàtil i apunta-les.
2. Instal·la o actualitza l'app d'escriptori.
3. Troba on es tria Cowork (o comprova que tens la interfície unificada).
4. Fes la tasca de la checklist i obre el Word resultant.
5. Si alguna cosa no funciona, apunta el missatge d'error exacte i pregunta-ho a Claude al Chat: "Tinc aquest error en obrir Cowork a Windows: ...".
:::

:::quiz
P: Quina d'aquestes feines és més per a Cowork que per al Chat?
- [ ] Traduir un mail a l'anglès
- [x] Agafar 5 Excels d'una carpeta, ajuntar-los i fer un informe en Word
- [ ] Explicar què és REACH
Explicació: Cowork brilla en encàrrecs de diversos passos que treballen amb fitxers.
:::

:::quiz
P: Pots fer servir Cowork amb el pla gratuït?
- [ ] Sí, sense límits
- [x] No, cal un pla de pagament; el Pro és suficient per començar
- [ ] Només al mòbil
Explicació: Cowork és per a plans de pagament (Pro, Max, Ultra, Team i Enterprise).
:::

:::quiz
P: Instal·les Claude en un ordinador sense permís d'administrador. Què passa?
- [ ] No s'instal·la res
- [x] L'app s'instal·la, però Cowork no estarà disponible
- [ ] Cowork funciona però més lent
Explicació: Cowork necessita activar funcions de Windows (virtualització) que demanen permís d'administrador.
:::

:::quiz
P: Vols fer servir Cowork al portàtil de l'empresa. Quin és el primer pas?
- [ ] Buscar a internet com activar la virtualització sense ser administrador
- [x] Escriure a IT per demanar el vistiplau i preguntar la política sobre IA
- [ ] Instal·lar-lo i, si funciona, ja està
Explicació: És un equip de l'empresa: IT decideix què s'hi instal·la. Mentrestant tens el pla B (portàtil de casa o claude.ai).
:::

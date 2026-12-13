---
modul: M11
leccio: L02
titol: La carpeta de treball — el primer encàrrec
durada_min: 15
nivell: avancat
objectius:
  - Crear una carpeta de treball segura per a Cowork
  - Connectar-la a una tasca i encarregar "ordena aquesta carpeta"
  - Revisar el pla abans d'aprovar-lo
material: [05-material-practica/cowork/carpeta-desordenada/]
---

# La carpeta de treball — el primer encàrrec

:::perque
Tots tenim una carpeta de "Baixades" o de "Clients" que és un calaix de sastre: ofertes, fitxes tècniques, fotos de visites, versions "final_final2". Cowork te la pot ordenar en minuts. Però la clau és **quina carpeta li dones**: només veurà el que tu li ensenyis.
:::

## La idea clau: Claude només veu les carpetes que tu connectes

Cowork **només pot llegir i escriure dins les carpetes que tu li connectes**. No veu la resta del portàtil. Per això, la millor pràctica és tenir **una carpeta de treball dedicada**:

- Crea `C:\Users\(el teu usuari)\Claude-Practica\` i treballa-hi.
- Hi copies els fitxers que necessites per a cada encàrrec (còpies, no originals, al principi).
- **No** connectis mai tot el disc `C:\` ni la carpeta d'usuari sencera.
- **Mai** una carpeta de xarxa de l'empresa (unitats tipus `S:` o `\\servidor\...`), ni el **OneDrive** o el **SharePoint** de l'empresa, ni cap carpeta amb fitxers reals de feina. Al portàtil de l'empresa, a Cowork només hi va **material fictici del curs** o dades anonimitzades.

:::compte
Als portàtils d'empresa, sovint la carpeta **Documents** i l'**Escriptori** es copien automàticament al OneDrive corporatiu (ho veuràs perquè tenen una icona de núvol o una marca verda a l'Explorador). Per això la carpeta de pràctica la crearem **fora** d'aquestes carpetes, directament dins la teva carpeta d'usuari. Si la nova carpeta també mostra la icona de núvol, para i pregunta-ho a IT.
:::

## Pas 1 — Prepara la carpeta de pràctica (3 minuts)

1. Obre l'Explorador de fitxers, escriu `%USERPROFILE%` a la barra d'adreces i prem **Enter**. Crea-hi una carpeta nova anomenada `Claude-Practica`. Comprova que **no** té la icona de núvol del OneDrive.
2. Copia-hi la carpeta `05-material-practica/cowork/carpeta-desordenada/` del curs. Té fitxers barrejats: ofertes, fitxes tècniques, notes de visita, fotos, factures de viatge.

## Pas 2 — Connecta la carpeta a la tasca (2 minuts)

1. Obre l'app d'escriptori i tria **Cowork** (o la interfície unificada).
2. A la caixa de text, fes servir l'opció per **triar una carpeta** (icona de carpeta o menú **+**) i selecciona `Claude-Practica\carpeta-desordenada`.
3. Windows o Claude et poden demanar permís per accedir-hi: accepta només aquesta carpeta.

[CAPTURA: selector de carpeta de Cowork amb la carpeta Claude-Practica seleccionada]

## Pas 3 — L'encàrrec (5 minuts)

:::prompt
Ordena aquesta carpeta. És documentació d'un comercial de productes químics.

Abans de moure res, mostra'm el pla:
1. Crea subcarpetes per tipus: Ofertes, Fitxes tècniques i SDS, Notes de visita, Factures i viatges, Fotos, Altres.
2. Dins d'Ofertes, una subcarpeta per client.
3. Reanomena els fitxers amb el format AAAA-MM-DD_Client_Tipus (per exemple 2026-10-14_PolimersIberia_Oferta.pdf). Si no saps la data o el client, deixa'l a "Altres" i digues-m'ho.
4. Si hi ha fitxers duplicats o versions antigues ("v1", "final", "final2"), no n'esborris cap: posa'ls en una subcarpeta "Revisar".
5. Al final, crea un fitxer "Índex.xlsx" amb la llista de fitxers, la carpeta on són i una línia de descripció de cadascun.
:::

Claude et mostrarà **el pla** abans de fer res. **Llegeix-lo.** Si alguna cosa no t'agrada ("no reanomenis les fotos"), digues-ho abans d'aprovar.

:::compte
Fixa't en la regla 4 del prompt: **"no n'esborris cap"**. Per defecte, Claude et demana permís abans d'esborrar definitivament fitxers de les carpetes connectades, però és millor deixar-ho clar d'entrada. Si veus un avís de permís per esborrar que no esperaves, clica **Deny** (Denegar).
:::

## Pas 4 — Revisa el resultat (3 minuts)

Obre la carpeta a l'Explorador de fitxers. Comprova:
- Hi ha les subcarpetes que esperaves?
- Els noms nous tenen sentit?
- Què hi ha a "Altres" i a "Revisar"?
- L'Índex.xlsx s'obre bé?

:::consell
**Instruccions de carpeta**: quan connectes una carpeta, pots donar-li instruccions permanents (per exemple: "els noms de fitxer sempre en format AAAA-MM-DD_Client_Tipus; els clients són fabricants de pintures, plàstics, detergents i empreses de tractament d'aigües"). Cowork les tindrà en compte cada vegada que treballis amb aquesta carpeta. Demana-li: "Crea unes instruccions per a aquesta carpeta amb les regles que hem fet servir avui".
:::

:::exercici
1. Crea `C:\Users\(el teu usuari)\Claude-Practica` i copia-hi la carpeta desordenada de pràctica.
2. Fes l'encàrrec "Ordena aquesta carpeta" amb el prompt.
3. Abans d'aprovar, canvia una cosa del pla (per exemple: "les fotos, per data i no per client").
4. Revisa el resultat i l'índex.
5. Pensa quina carpeta real de la teva feina t'agradaria ordenar així. **No la connectis**: apunta-la com a exemple per a IT, per si un dia l'empresa et dona un compte de Claude d'empresa.
:::

:::quiz
P: Quins fitxers del portàtil pot veure Cowork?
- [ ] Tots, un cop instal·lat
- [x] Només els de les carpetes que li connectes
- [ ] Només els de l'Escriptori
Explicació: Cowork treballa dins les carpetes que tu tries. Per això fem servir una carpeta de treball dedicada.
:::

:::quiz
P: Claude et mostra el pla per ordenar la carpeta. Què fas?
- [ ] L'aprovo directament, ja ho farà bé
- [x] El llegeixo i canvio el que no m'agradi abans d'aprovar
- [ ] Cancel·lo i ho faig jo a mà
Explicació: Revisar el pla és el moment més barat per corregir. Després, desfer canvis costa més.
:::

:::quiz
P: Quina carpeta és més adequada per connectar a Cowork?
- [ ] Tot el disc C:
- [ ] La carpeta d'usuari sencera, que hi ha de tot
- [x] Una carpeta de treball dedicada amb només els fitxers de l'encàrrec
Explicació: Com menys accés dones, menys riscos. Permisos justos per a cada feina.
:::

:::quiz
P: Al portàtil de l'empresa, pots connectar a Cowork la carpeta "Clients" del OneDrive de l'empresa?
- [ ] Sí, si només li demano que la llegeixi
- [ ] Sí, si després esborro la tasca
- [x] No: amb el compte personal, només carpetes amb material fictici o anonimitzat, mai xarxa ni OneDrive de l'empresa
Explicació: Seria treure fitxers de l'empresa cap al teu compte personal. Només amb un compte d'empresa i el vistiplau d'IT.
:::

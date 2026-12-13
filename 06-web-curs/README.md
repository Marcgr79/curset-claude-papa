# Web del curs

`index.html` és la web interactiva del curs. És **un sol fitxer autocontingut**: s'obre amb doble clic (Windows, Mac, mòbil) sense servidor ni internet.

## Com regenerar-la

Cada vegada que es canviï o s'afegeixi una lliçó a `01-fonaments/` … `04-skills-i-automatitzacio/` (o un extra a `07-xuleta-i-extres/`):

```bash
cd 06-web-curs
python3 build.py
```

A Windows: `py build.py` (o `python build.py`). Només cal Python 3.8 o més nou, sense instal·lar res més.

L'script mostra un resum (mòduls i lliçons trobats) i una llista d'**avisos**: capçaleres incompletes, blocs `:::` sense tancar, quizzes sense resposta correcta, fitxers de material que encara no existeixen… Els avisos no aturen el build.

Opcions:
- `python3 build.py --mostra` — inclou també les lliçons de `mostra/` (només en mòduls que no tenen cap fitxer real). Sense lliçons reals, les de mostra es fan servir automàticament.
- `python3 build.py --sortida ruta/index.html` — escriu el resultat en un altre lloc.

## Què llegeix

- `0[1-4]-*/MXX-00-index.md` → presentació del mòdul (títol, objectius, durada). La secció `## Lliçons` s'omet perquè la web ja en mostra la llista amb targetes.
- `0[1-4]-*/MXX-LYY-*.md` → lliçons, amb la capçalera YAML i els blocs de `00-coordinacio/GUIA-ESTIL.md` (`:::perque`, `:::prompt`, `:::exercici`, `:::consell`, `:::compte`, `:::quiz`).
- `07-xuleta-i-extres/*.md` → pàgines "Extres" (glossari, FAQ…). Els PDF/HTML d'aquella carpeta surten com a enllaços al menú.
- El bloc s'assigna per número de mòdul: M00–M05 Fonaments, M06–M09 Feina diària, M10–M11 Artifacts i Cowork, M12+ Skills i automatització.

Enllaços dins del Markdown:
- `05-material-practica/...` (com a enllaç o entre `cometes inverses`) → obre el fitxer de pràctica.
- Un enllaç a un fitxer `MXX-LYY-....md` → salta a aquella lliçó dins la web. `07-xuleta-i-extres/glossari.md` → pàgina del glossari.
- `[CAPTURA: …]` → requadre "aquí anirà una captura".
- `![text](captures/M00-L01-1.png)` → imatge, amb la ruta relativa al fitxer `.md`. S'incrusta dins `index.html`, que continua sent un sol fitxer.
- Al bloc `:::prompt`, el text `[entre claudàtors]` es ressalta com a "omple això".

## Funcions de la web

- Menú per blocs → mòduls → lliçons, amb anterior/següent i "Continua on ho vas deixar".
- Botó **Copiar** a cada prompt (funciona també obrint el fitxer amb doble clic).
- Mini-tests amb correcció immediata i explicació.
- Botó "Marca la lliçó com a feta" i barra de progrés. Progrés, respostes i preferències es desen al navegador (`localStorage`, clau `curset-claude-papa-v1`): és per ordinador i per navegador.
- Cerca a tot el curs (sense accents ni majúscules).
- Lletra A−/A+ (4 mides) i mode alt contrast.
- Adaptada a mòbil (menú lateral desplegable i botó flotant "Índex").

## Important

- Els enllaços al material (`../05-material-practica/...`) són relatius: **cal mantenir l'estructura de carpetes del curs**. Si es copia només `index.html` a un altre lloc (o es publica com a artifact), la web funciona però els enllaços als fitxers de pràctica no.
- No editis `index.html` a mà: es sobreescriu a cada build. El disseny és a `plantilla/` (`template.html`, `app.css`, `app.js`) i el parser a `build.py`.

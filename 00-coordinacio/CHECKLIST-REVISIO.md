# Checklist de revisió creuada

Revisa les lliçons d'un altre bloc. Corregeix directament els errors clars. Els dubtes de criteri apunta'ls a `DUBTES.md`, amb una opció per defecte.

1. **Exactitud:** cada afirmació sobre com funciona Claude (botons, menús, plans, límits, si està disponible a Windows o al pla Pro) s'ha de comprovar a la documentació oficial actual. Corregeix el que estigui obsolet.
2. **Decisions del 13/12** (`DUBTES.md`): portàtil d'empresa amb compte personal, cap connector corporatiu, Cowork només amb material fictici, pas "Parla amb IT" i pla B. Comprova que cap lliçó ho contradigui.
3. **Món fictici:** noms, empreses, productes i xifres d'acord amb `05-material-practica/MON-FICTICI.md` i amb els fitxers que existeixen.
4. **Pedagogia:** per a un home de 57 anys que no és tècnic.
   - Cada lliçó té el bloc :::perque, un "fes-ho" que ocupa almenys la meitat de la lliçó i una victòria concreta.
   - Res de jerga sense explicar.
   - Els passos són numerats i curts.
5. **Prompts:** es poden copiar tal qual, els [buits] són clars i estan en català (o en l'idioma del client, quan toca).
6. **Quizzes:**
   - una sola resposta correcta, que no sigui òbvia;
   - explicació útil;
   - preguntes sobre coses pràctiques, no de memòria.
7. **Català:** ortografia, accents i to de "tu", homogeni entre lliçons.
8. **Format:** capçalera YAML completa i blocs `:::` ben tancats. En acabar, executa `python3 06-web-curs/build.py` i comprova que no surti cap avís.
9. **Durada:** la `durada_min` ha de ser realista.

En acabar, a `ESTAT.md` posa una secció "Revisió de [bloc]" amb els canvis fets i els dubtes oberts.

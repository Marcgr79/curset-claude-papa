---
modul: M11
leccio: L03
titol: Tasques llargues — l'informe mensual a partir de diversos Excels
durada_min: 20
nivell: avancat
objectius:
  - Encarregar una tasca llarga de diversos passos amb fitxers
  - Saber què passa mentre Claude treballa (i si pots tancar el portàtil)
  - Revisar i verificar un informe generat
material: [05-material-practica/cowork/vendes-mensuals/]
---

# Tasques llargues — l'informe mensual a partir de diversos Excels

:::perque
L'informe mensual de vendes et pot menjar mig matí: obrir tres Excels, copiar, enganxar, fer gràfics, escriure els comentaris. Amb Cowork ho encarregues en 2 minuts, fas una trucada, i quan tornes tens un esborrany per revisar. El teu temps passa de "fer" a "revisar i decidir".
:::

## Pas 1 — Prepara els fitxers (2 minuts)

Copia la carpeta `05-material-practica/cowork/vendes-mensuals/` a `C:\Users\(el teu usuari)\Claude-Practica\`. Té tres Excels de vendes mensuals (setembre, octubre i novembre), amb un format lleugerament diferent cadascun, com passa a la vida real: a l'octubre els clients estan escrits diferent ("POLIMERS IBERIA, S.L.") i el de novembre ve en **tones** i en **milers d'euros**, i no té la columna de família de producte.

## Pas 2 — L'encàrrec (3 minuts)

Obre Cowork, connecta la carpeta `vendes-mensuals` i copia:

:::prompt
En aquesta carpeta hi ha 3 Excels de vendes mensuals (setembre, octubre i novembre) d'un comercial de productes químics. Prepara'm l'informe mensual de novembre.

1. Llegeix els 3 fitxers. Si tenen columnes amb noms diferents o clients escrits de maneres diferents, unifica-ho i explica'm què has canviat.
2. Crea un Excel "Vendes_Set-Nov_consolidat.xlsx" amb totes les dades juntes en una sola taula, i una pestanya de resum per client i per producte amb fórmules (no valors fixos).
3. Crea un Word "Informe_mensual_novembre.docx" d'unes 2 pàgines amb:
   - Resum executiu de 5 línies (vendes, tones, preu mitjà, variació vs octubre).
   - 3 gràfics: evolució mensual, top 10 clients, vendes per família de producte.
   - Clients que han baixat més d'un 15 % vs la mitjana dels dos mesos anteriors.
   - 3 propostes d'acció per a desembre.
4. No modifiquis els Excels originals.
5. Al final, digues-me quines xifres he de comprovar a mà i com.
:::

Revisa el pla que et proposa i aprova'l.

[CAPTURA: tasca de Cowork en curs, amb la llista de passos i el progrés]

## Mentre treballa: què pots fer?

- **Pots fer altres coses** al portàtil o al mòbil. Les tasques de Cowork funcionen als servidors de Claude i pots seguir-ne el progrés des de l'app del mòbil.
- **Però deixa l'app d'escriptori oberta i el portàtil encès i connectat**: aquesta tasca fa servir fitxers del portàtil, i Claude només hi pot arribar a través de l'app. Si tanques la tapa, s'aturarà quan hagi de llegir o desar fitxers.
- Si Claude té un dubte, et preguntarà i esperarà. Fes-hi un cop d'ull de tant en tant.
- Si veus que va per mal camí, pots aturar-la o escriure-li una correcció a mitja tasca: "Para: els imports estan en milers, no en euros".

:::compte
**Verifica sempre les xifres abans d'enviar l'informe a ningú.** Claude t'ha dit quines comprovar al punt 5: fes-ho. Obre un Excel original i comprova 2–3 números del resum. Un informe molt ben presentat amb una xifra equivocada és pitjor que no tenir informe.
:::

## Pas 3 — Revisa (5 minuts)

1. Obre el Word i l'Excel consolidat.
2. Fes les comprovacions que t'ha suggerit Claude. Xifres de referència: vendes de novembre **unes 730.300 €** (730,3 k€ a l'Excel), unes **724 tones**; octubre **760.187 €**. Polimers Iberia hauria de sortir entre els clients que més baixen (44.300 € al novembre). Si el total de novembre et surt de 730 €, Claude no ha vist que l'Excel està en milers: digues-li-ho.
3. Demana retocs a la mateixa tasca: "Al resum executiu, posa primer la variació en tones" o "Treu el gràfic per família, no aporta res".

:::consell
Si aquest informe el fas cada mes, al mòdul M13 aprendràs a convertir-lo en una **tasca programada**: Claude te'l prepararà sol el primer dia de cada mes. I al mòdul M12, a guardar-ne les instruccions com a **skill** perquè cada mes surti amb el mateix format.
:::

:::exercici
1. Copia la carpeta de vendes mensuals a la teva carpeta de treball.
2. Encarrega l'informe amb el prompt.
3. Mentre treballa, obre l'app del mòbil i comprova que hi veus el progrés.
4. Quan acabi, verifica 3 xifres a mà contra els Excels originals.
5. Demana 2 retocs a l'informe.
6. Apunta quant temps t'ha costat en total (encàrrec + revisió) i quant et costaria fer-ho a mà.
:::

:::quiz
P: Cowork està fent l'informe amb fitxers del teu portàtil. Pots tancar l'app d'escriptori?
- [ ] Sí, tot passa al núvol
- [x] No, ha de quedar oberta i connectada perquè Claude pugui llegir i desar els fitxers locals
- [ ] Sí, però només si tens el pla Max
Explicació: La tasca corre als servidors de Claude, però l'accés als fitxers del portàtil passa per l'app d'escriptori.
:::

:::quiz
P: Per què el prompt diu "no modifiquis els Excels originals"?
- [x] Per tenir sempre les dades de partida intactes per poder comprovar l'informe
- [ ] Perquè Cowork no sap modificar Excels
- [ ] Perquè els Excels són massa grans
Explicació: Treballar sobre còpies i guardar els originals és la millor xarxa de seguretat.
:::

:::quiz
P: L'informe té un aspecte impecable. Ja el pots enviar al teu cap?
- [ ] Sí, si es veu bé és que està bé
- [x] Primer comprovo unes quantes xifres clau contra els fitxers originals
- [ ] Sí, Claude ja l'ha revisat
Explicació: La responsabilitat de les xifres és teva. Un parell de minuts de comprovació eviten un mal moment.
:::

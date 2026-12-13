---
titol: Biblioteca de prompts
descripcio: 72 prompts plantilla per a la feina d'un comercial de químiques, ordenats per categoria.
---

# Biblioteca de prompts

Aquí tens **72 prompts llestos per copiar**. Cada un té **[buits entre claudàtors]** que has d'omplir amb les teves dades abans d'enviar-lo.

:::consell
**Com fer-los servir:**
1. Copia el prompt (botó "Copiar").
2. Enganxa'l al xat de Claude.
3. Substitueix cada **[buit]** per la teva informació. Esborra els claudàtors.
4. Si vols afinar més, afegeix-hi el que falti de la fórmula **COFT** (Context, Objectiu, Format, To).
5. Si la resposta no t'agrada, no comencis de nou: digues-li què canviar ("més curt", "més directe", "en anglès").
:::

:::compte
**Abans d'enganxar dades de l'empresa:** fes servir noms inventats o genèrics ("Client A", "Producte X") i preus indexats (base 100) si són confidencials. I **revisa sempre les xifres** que et doni Claude abans d'enviar-les a ningú. Ho tens explicat a M3.
:::

:::consell
**Quan tinguis les skills de M12**, algunes feines ja no necessiten prompt llarg: **visita-client** (preparar una visita), **oferta-preu** (3 opcions de preu amb marges), **informe-visita** (de notes a informe i mails) i **resposta-reclamacio** (respondre una queixa). Només cal dir-li, per exemple: *"Prepara la visita a [client] de dijous"*.
:::

**Categories:**
1. Mails (14)
2. Excel i dades (12)
3. Presentacions (10)
4. Recerca i mercat (11)
5. Viatges i mòbil (10)
6. Negociació (10)
7. Organització i aprendre (5)

---

## 1. Mails

### 1.1 Reescriure un mail meu
:::prompt
Reescriu aquest mail perquè sigui més clar i professional, sense canviar el que vull dir. To: [cordial / ferm / proper]. Màxim [6] línies.

[ENGANXA AQUÍ EL TEU ESBORRANY]
:::

### 1.2 Respondre un mail
:::prompt
He rebut aquest mail d'un client. Escriu-me una resposta en [anglès / castellà / català] que [accepti / rebutgi amablement / demani més informació sobre] [el tema]. To professional i cordial. Signa com a [el teu nom].

Mail rebut:
[ENGANXA EL MAIL]
:::

### 1.3 Mail en anglès a partir de notes en català
:::prompt
Escriu un mail en anglès per a [nom i càrrec del destinatari] de [empresa]. Vull dir-li això (en notes ràpides):
- [punt 1]
- [punt 2]
- [punt 3]
To: professional però proper. Fes-lo curt.
:::

### 1.4 Resumir un fil llarg
:::prompt
Resumeix aquest fil de mails en 5 punts: què demana el client, què li hem respost, què queda pendent, qui ha de fer què i amb quina data. Després proposa'm la següent resposta.

[ENGANXA EL FIL]
:::

### 1.5 Anunciar una pujada de preu
:::prompt
Escriu un mail per comunicar a [client] una pujada de preu del [X]% a [producte/família de productes] a partir del [data]. Motius: [p.ex. energia, matèries primeres, transport]. To: ferm però respectuós, valorant la relació. Inclou que estic disponible per parlar-ne per telèfon. Idioma: [idioma].
:::

### 1.6 Respondre una reclamació
:::prompt
Aquest client es queixa de [retard en l'entrega / qualitat / preu]. Escriu una resposta que: 1) mostri que l'entenem, 2) expliqui [el que ha passat / el motiu], 3) proposi [solució o pas següent], 4) no admeti culpa legal. To: empàtic i professional. Idioma: [idioma].

Mail del client:
[ENGANXA EL MAIL]
:::

### 1.7 Seguiment després d'una visita
:::prompt
Escriu un mail de seguiment per a [nom] de [empresa] després de la visita d'avui. Agraeix-li el temps, resumeix els acords ([acord 1], [acord 2]) i els propers passos ([qui fa què i quan]). Màxim 10 línies. Idioma: [idioma].
:::

### 1.8 Recordatori amable (factura, mostra, resposta pendent)
:::prompt
Escriu un recordatori amable per a [nom] sobre [la proposta que li vaig enviar el dia X / la mostra / la comanda pendent]. Que no soni pesat. 4 línies màxim. Idioma: [idioma].
:::

### 1.9 Dir que no sense perdre el client
:::prompt
Un client m'ha demanat [descompte / termini de pagament / entrega urgent] i no l'hi puc donar. Escriu un mail que digui que no de manera clara però que ofereixi una alternativa: [alternativa]. To: cordial. Idioma: [idioma].
:::

### 1.10 Traduir i adaptar
:::prompt
Tradueix aquest mail a [anglès / castellà / alemany / francès] però adapta'l perquè soni natural per a un client de [país]. No el tradueixis paraula per paraula. Després, explica'm en català qualsevol frase que hagis canviat de sentit.

[ENGANXA EL MAIL]
:::

### 1.11 Tres versions de to
:::prompt
Dona'm 3 versions d'aquest mail: una més formal, una més directa i una més propera. Digues-me en una línia quan faria servir cadascuna.

[ENGANXA EL MAIL]
:::

### 1.12 Revisar abans d'enviar
:::prompt
Revisa aquest mail abans que l'enviï a [client]. Digues-me: faltes, frases ambigües, qualsevol cosa que el client pugui interpretar malament i si el to és adequat per a [situació]. No el reescriguis tot, només marca'm els problemes.

[ENGANXA EL MAIL]
:::

### 1.13 Crear una plantilla
:::prompt
Crea'm una plantilla de mail per a [situació repetitiva, p.ex. "enviar una oferta", "confirmar una comanda"] amb [buits] on hagi d'omplir les dades. Fes una versió en català, una en castellà i una en anglès.
:::

### 1.14 Mail a un company intern
:::prompt
Escriu un mail intern per a [departament: logística / tècnic / atenció al client] demanant [el que necessito] per al client [client] abans del [data]. Explica per què és urgent: [motiu]. Curt i directe.
:::

---

## 2. Excel i dades

:::consell
Per a aquests prompts, **adjunta primer l'Excel** al xat (icona del clip o arrossegant el fitxer) i després enganxa el prompt.
:::

### 2.1 Entendre un Excel nou
:::prompt
T'adjunto un Excel. Explica'm en 5 línies què conté: quines columnes hi ha, quin període cobreix i què et sembla més important. Després suggereix-me 3 preguntes interessants que li podria fer.
:::

### 2.2 Preguntes en llenguatge normal
:::prompt
Amb aquest Excel de vendes: quins són els [5] clients que més han crescut entre [any 1] i [any 2]? I els que més han baixat? Dona'm una taula amb client, vendes de cada any i % de canvi.
:::

### 2.3 Càlcul de marge
:::prompt
Amb aquest Excel de preus i costos, calcula el marge brut (en € i en %) de cada producte. Ordena'ls de menor a major marge i marca'm els que estiguin per sota del [X]%.
:::

### 2.4 Escenari de pujada de costos
:::prompt
Si el cost de [matèria primera / energia] puja un [X]%, i aquest cost representa el [Y]% del cost total de [producte], quant hauria de pujar el preu de venda per mantenir el marge actual del [Z]%? Ensenya'm el càlcul pas a pas.
:::

### 2.5 Taula d'escenaris
:::prompt
Fes-me una taula d'escenaris per a [producte]: preu actual [preu] €/kg, cost actual [cost] €/kg. Columnes: pujada de cost del 0%, 5%, 10%, 15%. Files: pujada de preu del 0%, 3%, 6%, 9%. A cada cel·la, el marge resultant en %.
:::

### 2.6 Efecte de la divisa
:::prompt
Venc [producte] a [client] a [preu] USD/tona. El cost està en euros: [cost] €/tona. Calcula el marge en euros amb un canvi EUR/USD de [1,05], [1,10] i [1,15]. Explica'm quin risc tinc.
:::

### 2.7 Gràfic
:::prompt
Fes-me un gràfic de [vendes / volum / marge] per [mes / regió / client] amb les dades d'aquest Excel. Vull que es vegi clarament [la tendència / qui creix més]. Afegeix-hi un títol que expliqui la conclusió.
:::

### 2.8 Netejar dades
:::prompt
Aquest Excel està desordenat: [noms de clients escrits de maneres diferents / dates en formats diferents / files buides]. Neteja'l i torna-me'l com a Excel nou. Explica'm què has canviat.
:::

### 2.9 Crear un Excel nou amb fórmules
:::prompt
Crea'm un Excel per calcular ofertes amb aquestes columnes: producte, quantitat (kg), cost unitari, preu unitari, descompte %, preu final, marge € i marge %. Que les últimes columnes siguin fórmules (no valors fixos) perquè jo només hagi d'omplir les primeres. Posa-hi 3 files d'exemple.
:::

### 2.10 Explicar una fórmula
:::prompt
Explica'm què fa aquesta fórmula d'Excel en paraules senzilles, i si té algun error: [ENGANXA LA FÓRMULA]
:::

### 2.11 Resum per al cap
:::prompt
A partir d'aquest Excel, escriu-me un resum de 5 punts per al meu cap sobre com van les vendes de [regió/producte] aquest [trimestre/any]: el que va bé, el que va malament i una recomanació. Xifres arrodonides.
:::

### 2.12 Comprovar els càlculs
:::prompt
Revisa els càlculs que m'has fet abans. Torna a fer-los des de zero, digues-me si coincideixen i, si no, quin és el correcte i per què.
:::

---

## 3. Presentacions

### 3.1 De notes a presentació
:::prompt
Fes-me una presentació en PowerPoint (.pptx) de [8] diapositives per presentar [producte/proposta] a [client/tipus de client]. Aquestes són les meves notes:
[ENGANXA LES NOTES]
Estil: net i professional, poc text per diapositiva, una idea per diapositiva.
:::

### 3.2 Estructura primer
:::prompt
Abans de fer cap presentació, proposa'm l'estructura (títol de cada diapositiva + 1 línia del que hi aniria) per a una presentació de [durada] minuts a [client] sobre [tema]. L'objectiu és que el client [decideixi / entengui / accepti] [el que vull].
:::

### 3.3 Millorar una presentació existent
:::prompt
T'adjunto una presentació vella. Digues-me les 5 coses que milloraries (massa text, ordre, missatge poc clar...) i després fes-me una versió nova aplicant-les.
:::

### 3.4 Adaptar-la a un altre client
:::prompt
Aquesta presentació la vaig fer per a [client A, sector X]. Adapta-la per a [client B], que és del sector [Y] i li preocupa sobretot [preu / sostenibilitat / seguretat de subministrament]. Canvia exemples i missatges, mantén l'estructura.
:::

### 3.5 Una diapositiva de valor
:::prompt
Escriu-me el text d'una sola diapositiva que expliqui per què [el nostre producte] val més que [l'alternativa més barata]. Màxim 3 punts curts, pensant en el que importa a un [director de compres / cap de planta].
:::

### 3.6 El discurs
:::prompt
Per a cada diapositiva d'aquesta presentació, escriu-me què he de dir (1 minut per diapositiva), en to natural, com si ho expliqués jo. Idioma: [idioma].
:::

### 3.7 Preguntes difícils
:::prompt
Fes de director de compres de [tipus d'empresa] que acaba de veure aquesta presentació. Fes-me les 8 preguntes més difícils que em podria fer i, per a cadascuna, suggereix-me una bona resposta.
:::

### 3.8 Resum d'una pàgina (one-pager)
:::prompt
Converteix aquesta presentació en un document d'una pàgina per deixar al client després de la reunió: titular, 3 beneficis, dades clau i contacte.
:::

### 3.9 Traduir la presentació
:::prompt
Tradueix aquesta presentació a [idioma]. Mantén el format. Si algun terme tècnic té una traducció habitual al sector químic en aquell idioma, fes-la servir.
:::

### 3.10 Revisar com si fos el client
:::prompt
Llegeix aquesta presentació com si fossis [client] i digues-me sincerament: què és convincent, què és avorrit, què no s'entén i què hi trobes a faltar.
:::

---

## 4. Recerca i mercat

:::compte
Per a recerca, assegura't que Claude té la **cerca web activada** (ho veuràs a M9). I **demana sempre les fonts**: obre'n alguna per comprovar que diu el que Claude diu.
:::

### 4.1 Preparar una visita a un client
:::prompt
Prepara'm una fitxa de visita per a [empresa client] ([ciutat/país]). Busca a la web: què fan, mida aproximada, plantes, notícies dels últims 12 mesos, canvis de directius i possibles necessitats de [tipus de producte químic]. Acaba amb 5 preguntes que els podria fer. Cita les fonts.
:::

### 4.2 Competidor
:::prompt
Fes-me un resum de [competidor]: productes que competeixen amb [la nostra família de productes], notícies recents (inversions, tancaments, adquisicions), punts forts i febles. Cita les fonts.
:::

### 4.3 Comparativa de competidors
:::prompt
Fes-me una taula comparativa de [competidor 1], [competidor 2] i [competidor 3] per a [família de productes] a [Europa / Espanya]: presència, posicionament, notícies recents. Cita les fonts i digues-me què no has pogut verificar.
:::

### 4.4 Tendències del sector
:::prompt
Quines són les 5 tendències més importants dels últims 6 mesos per al mercat de [producte/sector, p.ex. resines, dissolvents, additius per a plàstics] a Europa? Per a cadascuna: què és, per què m'importa com a comercial i font.
:::

### 4.5 Regulació (REACH, CLP...)
:::prompt
Explica'm en llenguatge senzill què ha canviat recentment a [REACH / CLP / la normativa de...] que afecti [producte/sector]. Què ha de saber un comercial per parlar-ne amb clients? Cita fonts oficials (ECHA, Comissió Europea).
:::

### 4.6 Preus de matèries primeres
:::prompt
Com ha evolucionat el preu de [matèria primera, p.ex. propilè, gas natural, etilè] a Europa els últims [6] mesos? Què diuen els analistes que passarà? Dona'm fonts i data de cada dada.
:::

### 4.7 Recerca profunda (Research)
:::prompt
Fes una recerca a fons sobre el mercat de [producte] a [país/regió]: mida, creixement, principals clients finals, principals proveïdors, preus i riscos. Vull un informe de 2 pàgines amb fonts.
:::

### 4.8 Entendre un sector client
:::prompt
Explica'm com funciona el sector de [sector del client, p.ex. pintures, adhesius, cosmètica] com si fos un comercial nou: com guanyen diners, què els preocupa, per a què fan servir [el nostre tipus de producte] i quines paraules fan servir.
:::

### 4.9 Resumir un informe llarg
:::prompt
T'adjunto un informe de [número] pàgines. Resumeix-me'l en 1 pàgina: conclusions principals, xifres clau i què significa per a la meva feina com a comercial de [producte].
:::

### 4.10 Explicar una fitxa tècnica o de seguretat
:::prompt
T'adjunto la fitxa [tècnica / de seguretat] de [producte]. Explica'm en llenguatge senzill: per a què serveix, propietats clau, riscos principals i com s'ha d'emmagatzemar. Després, 3 arguments de venda que en pugui treure.
:::

### 4.11 Verificar una dada
:::prompt
M'has dit que [dada]. D'on ho has tret? Dona'm la font exacta i digues-me com de segur n'estàs. Si no ho pots verificar, digues-m'ho clarament.
:::

---

## 5. Viatges i mòbil

:::consell
Aquests prompts estan pensats per a l'**app del mòbil**. Molts els pots **dictar amb la veu** en comptes d'escriure'ls.
:::

### 5.1 Resum express abans de la reunió
:::prompt
Tinc una reunió en 15 minuts amb [nom], [càrrec] de [empresa]. Dona'm en 5 punts el que he de recordar: [enganxa o dicta el que saps / "busca-ho a la web"]. I 2 preguntes per començar la conversa.
:::

### 5.2 Notes de visita dictades
:::prompt
Ara et dictaré les notes d'una visita a [client]. Ordena-les en: assistents, temes parlats, necessitats del client, acords, propers passos (qui, què, quan) i riscos. Després escriu-me el mail de seguiment.
[DICTA LES NOTES]
:::

### 5.3 Targeta de visita
:::prompt
[Adjunta la foto de la targeta.] Extreu-ne nom, càrrec, empresa, telèfon, mail i adreça en format llest per copiar als contactes. Afegeix una nota: "Conegut a [lloc/fira] el [data], parlem de [tema]".
:::

### 5.4 Foto d'una pissarra o document
:::prompt
[Adjunta la foto.] Passa a net el que hi ha en aquesta [pissarra / document / pàgina de llibreta]. Organitza-ho en punts i digues-me si hi ha alguna cosa que no s'entengui bé.
:::

### 5.5 Foto d'una etiqueta de producte
:::prompt
[Adjunta la foto de l'etiqueta.] Què diu aquesta etiqueta? Explica'm els pictogrames de perill i les frases H i P en llenguatge senzill. Recorda que ho verificaré amb la fitxa de seguretat oficial.
:::

### 5.6 Traductor en directe
:::prompt
Fes de traductor. Tot el que t'escrigui en català, tradueix-ho a [idioma] de manera natural. Tot el que t'escrigui en [idioma], tradueix-ho al català. Només la traducció, sense comentaris.
:::

### 5.7 Mail ràpid des del mòbil
:::prompt
Escriu-me un mail curt per a [nom] dient que [arribo tard / canviem la reunió a les X / li envio la proposta demà]. To cordial. Idioma: [idioma]. Llest per copiar.
:::

### 5.8 Etiqueta i costums d'un país
:::prompt
Vaig a [país] a visitar [tipus de client]. Què he de saber de costums de negoci: salutacions, puntualitat, regals, temes a evitar, com negocien? 6 punts curts.
:::

### 5.9 Organitzar un viatge de visites
:::prompt
Aquesta setmana he de visitar aquests clients: [client 1 a ciutat A], [client 2 a ciutat B], [client 3 a ciutat C]. Proposa'm un ordre lògic de visites des de [ciutat d'origen] per perdre el mínim temps, amb una estimació de temps de desplaçament entre cada una.
:::

### 5.10 Preparar-me al taxi (mode veu)
:::prompt
Fes-me un repàs oral de 3 minuts sobre [client]: qui és, què li venem, quin problema té ara i què vull aconseguir avui. Després fes-me 2 preguntes per comprovar que ho tinc clar.
:::

---

## 6. Negociació

### 6.1 Preparar una negociació anual
:::prompt
Preparo la negociació anual de contracte amb [client]. Situació: volum [X] tones/any, preu actual [índex o €], ens volen demanar [descompte / més termini / exclusivitat]. Nosaltres volem [pujada / mantenir preu / més volum]. Ajuda'm a preparar: el meu objectiu ideal, el mínim acceptable, què puc cedir i a canvi de què, i els seus arguments probables.
:::

### 6.2 Simulació (role-play)
:::prompt
Fes de director de compres dur de [tipus d'empresa]. Jo et presentaré una pujada del [X]% a [producte]. Respon com ho faria ell, posa-m'ho difícil. Quan escrigui "PAUSA", deixa el paper i digues-me què he fet bé i què he de millorar.
:::

### 6.3 Arguments per a una pujada de preu
:::prompt
Dona'm els 6 millors arguments per justificar una pujada del [X]% a [producte] davant de [client]. Context: [costos d'energia, matèries primeres, inversió en qualitat/servei...]. Per a cada argument, la frase que faria servir a la reunió.
:::

### 6.4 Respondre objeccions
:::prompt
El client m'ha dit: "[objecció, p.ex. 'El vostre competidor ens ho deixa un 8% més barat']". Dona'm 4 maneres diferents de respondre, de la més suau a la més ferma.
:::

### 6.5 Contrapartides
:::prompt
El client vol un descompte del [X]%. Fes-me una llista de 8 contrapartides que li podria demanar a canvi (volum, termini, durada del contracte, forma de pagament...), ordenades per valor per a nosaltres.
:::

### 6.6 Comparar ofertes
:::prompt
Compara aquestes [2/3] propostes per al client: [proposta A: preu, volum, termini, condicions] vs [proposta B: ...]. Quina ens convé més i per què? Fes una taula i calcula el valor total de cada una per a nosaltres.
:::

### 6.7 Preparar la trucada difícil
:::prompt
He de trucar a [client] per dir-li [mala notícia: retard, pujada, falta de producte]. Escriu-me un guió curt: com començar, què dir, com respondre si s'enfada i com tancar amb un pas següent.
:::

### 6.8 Resum de condicions acordades
:::prompt
Ordena aquests acords de la negociació d'avui en un resum clar per enviar al client i confirmar-los per escrit: [ENGANXA O DICTA ELS ACORDS]. Marca-hi qualsevol punt ambigu que convingui aclarir.
:::

### 6.9 Llegir entre línies
:::prompt
Llegeix aquest mail del client i digues-me: què creus que vol realment, quina és la seva posició de força, i què està evitant dir. Després proposa'm l'estratègia de resposta.

[ENGANXA EL MAIL]
:::

### 6.10 Pla de compte
:::prompt
Ajuda'm a fer un pla de compte per a [client] per a l'any vinent: situació actual (volum, productes, quota que tenim), oportunitats, riscos, objectius trimestrals i accions concretes. Format: taula d'una pàgina.
:::

---

## 7. Organització i aprendre

### 7.1 Que em faci preguntes
:::prompt
Vull que m'ajudis amb [tasca]. Abans de començar, fes-me les preguntes que necessitis per fer-ho bé (màxim 5), una a una.
:::

### 7.2 Planificar la setmana
:::prompt
Aquesta setmana tinc: [llista de reunions, viatges, entregues]. Ajuda'm a organitzar-la: què és urgent, què puc delegar, i quan hauria de preparar cada cosa. Fes-me una taula dia per dia.
:::

### 7.3 Explicar-me una cosa nova
:::prompt
Explica'm [concepte, p.ex. "què és un artifact" / "la diferència entre marge i markup"] com si fos un comercial amb molta experiència però que no és tècnic. Amb un exemple del sector químic.
:::

### 7.4 Millorar el meu prompt
:::prompt
Vull demanar-te [el que vull aconseguir]. Escriu-me tu el millor prompt per demanar-ho, i explica'm per què és millor que el que jo hauria escrit.
:::

### 7.5 Què has entès?
:::prompt
Abans de fer res, resumeix-me en 3 línies què has entès que et demano. Si hi ha alguna cosa que no està clara, pregunta-m'ho.
:::

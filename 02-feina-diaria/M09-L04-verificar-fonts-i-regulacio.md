---
modul: M09
leccio: L04
titol: Verificar fonts i treballar amb regulació (REACH)
durada_min: 15
nivell: intermedi
objectius:
  - Aplicar una revisió ràpida de 4 punts a qualsevol resposta de recerca
  - Extreure i explicar la informació d'una fitxa tècnica
  - Fer servir Claude per entendre regulació (REACH) sense donar-li l'última paraula
material: [05-material-practica/documents/fitxa-tecnica-ficticia.pdf]
---

# Verificar fonts i treballar amb regulació (REACH)

:::perque
En regulació i en dades tècniques, un error no és una anècdota: pot ser un problema legal o un client perdut. Claude t'ajuda moltíssim a entendre documents tècnics i normatives llargues, i a preparar les preguntes correctes. Però l'última paraula la tenen les fonts oficials i el teu departament de regulació. En aquesta lliçó aprendràs a treballar amb aquest equilibri.
:::

## La revisió de 4 punts

Abans de fer servir qualsevol dada de recerca davant un client o el teu director, passa aquesta revisió (1 minut):

1. **Té font?** Si no hi ha citació, no és una dada: és una opinió.
2. **La font és seriosa?** Organisme oficial, associació del sector, empresa, premsa reconeguda. Un fòrum o un blog anònim no compta.
3. **És recent?** Mira la data. En preus i regulació, sis mesos és molt.
4. **Diu el que Claude diu que diu?** Obre-la i comprova-ho. De tant en tant, Claude resumeix malament o barreja dues fonts.

:::consell
Pots demanar a Claude que faci ell mateix una primera revisió: "Revisa la teva resposta anterior: quines dades no tenen una font sòlida o són estimacions? Marca-les." Sovint ho reconeix. Però la comprovació final de les dades clau la fas tu.
:::

## Pas 1 — Entendre una fitxa tècnica

Puja `fitxa-tecnica-ficticia.pdf` (fitxa tècnica fictícia de l'emulsió acrílica Vallacryl E-45):

:::prompt
Aquesta és la fitxa tècnica d'una emulsió acrílica per a pintures que venc. Fes-me:
1. Un resum en 5 punts per explicar-la a un comprador que no és tècnic.
2. Una taula amb les propietats clau (viscositat, contingut en sòlids, pH, TMFF, etc.) i el seu rang, i si són valors típics o especificació.
3. Quines aplicacions recomana i quines no.
4. Tota la informació relacionada amb seguretat, emmagatzematge i regulació (REACH, classificació de perill) que aparegui al document.

Si alguna dada no apareix al document, digues "no apareix" en lloc de suposar-la.
:::

:::compte
Fixa't en la diferència entre el que **diu el document** i el que Claude **sap en general**. Per a dades tècniques del teu producte, només val el que diu el document oficial. Si Claude afegeix informació que no és a la fitxa ("aquesta resina és compatible amb..."), pregunta-li: "Això ho diu el document o ho dedueixes tu?".
:::

## Pas 2 — Entendre REACH sense perdre's

REACH és el reglament europeu de substàncies químiques (Reglament (CE) núm. 1907/2006), gestionat per l'Agència Europea de Substàncies i Mescles Químiques (ECHA). Els clients et pregunten per substàncies extremadament preocupants (SVHC), la "llista de candidates", restriccions noves... Claude t'ajuda a entendre-ho i a respondre amb criteri:

:::prompt
Un client fabricant de pintures em pregunta: "Hi ha alguna novetat de REACH que ens pugui afectar el 2027, sobretot noves substàncies a la llista de candidates SVHC o restriccions noves que afectin pintures i recobriments?"

Busca a internet informació actualitzada, prioritzant fonts oficials (web de l'ECHA, Comissió Europea, Diari Oficial de la UE) i associacions del sector. Explica-m'ho en llenguatge senzill: què és cada cosa, quines dates són importants i quin impacte pot tenir en un fabricant de pintures. Indica clarament què és oficial i aprovat, i què és només una proposta o en discussió.
:::

La darrera frase és clau: en regulació hi ha molta diferència entre "proposat", "en consulta" i "aprovat i publicat".

## Pas 3 — Preparar la resposta al client (sense comprometre't)

:::prompt
Amb aquesta informació, redacta'm una resposta al client en castellà que:
- Mostri que estem al dia i ens ho prenem seriosament.
- No faci cap afirmació legal ni prometi res sobre la composició dels nostres productes.
- Digui que el nostre departament de regulació li confirmarà els detalls per als productes que ens compra.
I a part, fes-me una llista de les 3 preguntes concretes que he de fer al meu departament de regulació.
:::

:::compte
**Mai confirmis a un client res sobre la composició, la classificació o el compliment regulatori d'un producte només perquè ho digui Claude.** Això ho ha de confirmar el departament de regulació o de seguretat de producte, amb la fitxa de dades de seguretat (FDS) oficial. Claude t'ajuda a entendre-ho i a fer les preguntes bones, no a signar-ho.
:::

:::exercici
**Fitxa tècnica i consulta REACH** (10 minuts)

1. Fes el pas 1 amb `fitxa-tecnica-ficticia.pdf`. Hi ha alguna dada que Claude hagi afegit que no sigui al document?
   Pregunta extra: "Un client em diu que el Vallacryl li surt amb la viscositat alta a l'hivern. Hi ha res a la fitxa que ho pugui explicar?" (Pista: mira l'apartat d'emmagatzematge. És el cas real de Pintures Mediterrània.)
2. Fes el pas 2. Obre almenys una font oficial (ECHA o Comissió Europea) de les que citi.
3. Aplica la revisió de 4 punts a 2 dades de la resposta.
4. Fes el pas 3 i desa les 3 preguntes per al teu departament de regulació.
5. Bonus: demana-li "Fes-me un glossari d'una pàgina amb els 10 termes de REACH que més em preguntaran els clients, explicats per a un comercial".
:::

## Mini-test

:::quiz
P: Quin d'aquests NO és un dels 4 punts de la revisió ràpida?
- [ ] Té font?
- [ ] És recent?
- [x] Sona convincent?
Explicació: Que una resposta soni convincent no vol dir que sigui certa. Els 4 punts són: té font, és seriosa, és recent i diu el que Claude diu.
:::

:::quiz
P: Un client et pregunta si el vostre producte conté alguna substància SVHC. Què fas?
- [ ] Li responc el que em diu Claude
- [x] Faig servir Claude per entendre el tema i preparar la consulta, però la resposta oficial la dona el departament de regulació
- [ ] No li responc
Explicació: La composició i el compliment regulatori són informació oficial amb responsabilitat legal. Claude t'ajuda a preparar-ho, però no pot ser la font.
:::

:::quiz
P: Claude et diu que "la Comissió restringirà la substància X el 2027". Què has de comprovar?
- [ ] Res, si ho diu és oficial
- [x] Si és una restricció aprovada i publicada o només una proposta en discussió, i a quina font oficial apareix
- [ ] Si altres comercials ho saben
Explicació: En regulació hi ha molta diferència entre proposta i norma aprovada. Les fonts oficials (ECHA, Diari Oficial de la UE) ho aclareixen.
:::

## Victòria

Saps fer servir Claude per entendre fitxes tècniques i regulació complexa, i saps exactament on és el límit: tu prepares les preguntes, les fonts oficials i el teu departament donen les respostes. Has acabat el Bloc 2: ara la teva feina diària (mails, Excels, presentacions i recerca) va el doble de ràpid.

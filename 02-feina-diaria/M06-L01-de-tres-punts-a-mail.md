---
modul: M06
leccio: L01
titol: De tres punts a un mail (en qualsevol idioma)
durada_min: 15
nivell: basic
objectius:
  - Convertir idees en brut en un mail professional
  - Canviar el to i la llargada amb una sola frase
  - Escriure el mateix mail en castellà, anglès o francès sabent què dius
material: [05-material-practica/mails/mail-desordenat-per-reescriure.txt]
---

# De tres punts a un mail (en qualsevol idioma)

:::perque
Tu ja saps **què** vols dir al client; el que costa és trobar les paraules, sobretot en anglès o francès i a les 11 de la nit a l'hotel. Amb Claude escrius les idees com et surtin (fins i tot amb faltes) i en 30 segons tens el mail net. El teu temps va a pensar, no a redactar.
:::

## La fórmula: idees + destinatari + to

Un bon prompt de mail té quatre peces (ho vas veure al M2):

1. **Qui és el destinatari** i quina relació hi tens.
2. **Què ha de quedar clar** (les teves idees, en brut).
3. **Quin to** vols (cordial, ferm, urgent, de disculpa...).
4. **Format**: idioma, llargada, si vols assumpte.

No cal que les idees estiguin ben escrites. Claude entén "camió dimecres, no abans, perdó, et truco demà".

## Prova-ho ara: un seguiment després d'una visita

Ahir vas visitar Pintures Mediterrània, a Quart de Poblet. Copia això a Claude:

:::prompt
Escriu un mail de seguiment després d'una visita comercial.

Destinatari: Vicent Esteve, director tècnic de Pintures Mediterrània SA. Relació bona, de molts anys, ens tutegem.
Idees que vull transmetre:
- gràcies per la visita d'ahir a la planta
- li enviaré 5 kg de mostra del dispersant Vallsperse D-40 abans de Nadal, a la seva atenció
- el nostre cap de qualitat, en Xavier Soler, els pot fer una formació de 2 hores sobre manipulació de biocides al gener o febrer
- quedem en trucar-nos la setmana del 12 de gener per tancar la data de la prova

To: cordial i proper, però professional. En castellà. Màxim 8 línies. Posa-hi també una línia d'assumpte.
:::

Llegeix-lo. Si et sona massa "de manual", passa al pas següent.

## Corregir sense reescriure

La gràcia és que **no tornes a començar mai**. Escriu a sota, a la mateixa conversa, una d'aquestes ordres (o les teves):

:::prompt
Fes-lo més curt i més directe, sense frases fetes com "espero que estiguis bé". Que soni com jo, un comercial que fa 30 anys que és al sector.
:::

Altres ordres que funcionen molt bé:

- "Treu-li formalitat, que és un amic."
- "Fes-lo més ferm: la mostra gratuïta és només per a aquest mes."
- "Dona'm 3 opcions d'assumpte."
- "Afegeix una postdata recordant-li que la comanda gran abans del 20 de desembre manté el preu d'enguany."

:::consell
Si sempre corregeixes les mateixes coses ("no posis 'espero que estiguis bé'", "signa amb 'Una abraçada'"), posa-ho a les **instruccions del teu Projecte** (M5). Així Claude ho farà sol cada vegada.
:::

## El mateix mail en un altre idioma

Tens clients a França, Dinamarca i Alemanya. El teu francès és de supervivència. Prova:

:::prompt
Ara escriu un mail semblant per a una altra clienta, Claire Moreau, compradora de Revêtements du Rhône SARL (Lió). Amb ella ens tractem de "vous" i la relació és més formal. Idees: gràcies per la reunió de la setmana passada, li enviaré la fitxa tècnica del Vallpox L-200 i proposo visitar-los el 20 de gener. En francès, amb les fórmules de salutació i comiat que es fan servir a França. A sota, posa'm una traducció literal al català perquè entengui exactament què li estic dient.
:::

La darrera frase és la clau: **mai enviïs un mail en un idioma que no domines sense saber què diu**. Demana sempre la traducció de control. Funciona igual amb l'anglès (per a en Lars, de Nordhavn Plastics) o l'alemany.

:::compte
Claude escriu molt bé en anglès, castellà, francès, alemany o italià, però els noms de productes, números de comanda, preus i dates els has de revisar tu. Si li dones "1,89 €/kg", comprova que en un mail en anglès no hagi quedat "1.89" mal interpretat, o una data 05/01 que per a un client anglès és el 5 de gener i per a un nord-americà, l'1 de maig.
:::

:::exercici
**Primer, el mail desordenat; després, el teu mail real** (10 minuts)

1. Obre `05-material-practica/mails/mail-desordenat-per-reescriure.txt`: és un esborrany escrit al tren per a en Vicent Esteve, que barreja cinc temes (viscositat, preus, mostres, factura...). Enganxa'l a Claude i demana: "Converteix això en un mail clar i professional, en castellà, amb un paràgraf curt per tema i les accions ben visibles".
2. Demana almenys **dues correccions** a la mateixa conversa ("més curt", "posa les accions en una llista al final"...).
3. Ara pensa en un mail **real** que hagis d'enviar avui o demà i que et faci mandra. Escriu les idees en 3–5 punts, en brut. **Canvia el nom de l'empresa del client** per un d'inventat i no posis preus reals de contracte (recorda el M3).
4. Fes servir la fórmula: destinatari + idees + to + format.
5. Copia el resultat al teu correu, torna a posar el nom real i revisa-ho una última vegada abans d'enviar.

Apunta quant de temps t'ha costat. Compara-ho amb el que hauries trigat tu sol.
:::

## Mini-test

:::quiz
P: Claude t'ha escrit un mail massa llarg. Què fas?
- [ ] Obres una conversa nova i ho tornes a demanar tot des de zero
- [x] Escrius a sota "fes-lo la meitat de llarg" a la mateixa conversa
- [ ] L'escurces tu a mà
Explicació: Claude recorda tota la conversa. Corregir amb una frase és el més ràpid i cada correcció l'acosta més al teu estil.
:::

:::quiz
P: Has escrit un mail en francès amb Claude i no domines l'idioma. Què és imprescindible abans d'enviar-lo?
- [ ] Res, Claude no s'equivoca en idiomes
- [ ] Passar-lo per un altre traductor
- [x] Demanar-li una traducció literal al català i revisar xifres, dates i noms
Explicació: Claude tradueix molt bé, però tu signes el mail. Amb la traducció de control saps exactament què envies, i les xifres sempre les revises tu.
:::

:::quiz
P: Quina d'aquestes peces NO cal posar al prompt d'un mail?
- [ ] Qui és el destinatari i quina relació hi tens
- [ ] El to que vols
- [x] Les idees ben redactades i sense faltes
Explicació: Les idees poden anar en brut. El que necessita Claude és context (qui, què, to, format); la redacció és feina seva.
:::

## Victòria

Has convertit un esborrany caòtic en un mail clar, has escrit un mail real en una fracció del temps i saps fer-ne la versió en francès sabent exactament què dius. A partir d'ara, cap mail difícil ha de quedar a la safata "ja ho faré".

# Skills llestes per instal·lar

Quatre "rutines" (skills) pensades per a la feina d'un comercial de químiques:

| Skill | Què fa | Fitxer per pujar |
|---|---|---|
| `visita-client` | Prepara una visita: perfil, agenda, preguntes, argumentari, objeccions | `visita-client.zip` |
| `oferta-preu` | Calcula marges i preu mínim, 3 opcions de preu i el mail d'oferta | `oferta-preu.zip` |
| `informe-visita` | De notes desordenades a informe amb accions, responsables i dates | `informe-visita.zip` |
| `resposta-reclamacio` | Analitza una queixa i redacta la resposta (versió ferma i conciliadora) | `resposta-reclamacio.zip` |

Cada carpeta conté un `SKILL.md` amb el format oficial: capçalera YAML amb `name` (minúscules i guions, màx. 64 caràcters) i `description` (què fa i quan s'ha de fer servir, ≤200 caràcters), i a sota les instruccions. El `.zip` té la carpeta de la skill a l'arrel, tal com demana Claude.

## Com instal·lar-les a Claude (web o app d'escriptori)
Són els mateixos passos que la lliçó **M12-L02**. Verificat a support.claude.com ("Use skills in Claude" i "How to create custom skills", desembre 2026). La interfície canvia sovint: si no veus exactament aquests botons, pregunta-li a Claude "On són les skills a la meva app?".

1. **Activa l'opció necessària:** clica el teu nom (a baix a l'esquerra) → **Settings** → **Capabilities** → comprova que **Code execution and file creation** està activat (en algunes versions es diu **Create and edit files**). Sense això les skills no funcionen.
2. **Puja la skill** (no descomprimeixis el `.zip` ni li canviïs el nom):
   - Barra lateral **Customize** → **Skills** → botó **+** → **+ Create skill** → **Upload a skill** → tria el `.zip`.
   - Si a la barra lateral no hi ha **Customize** però sí **Plugins**: **Plugins** → **Add** → **Upload plugin** → tria el mateix `.zip`. Apareixerà a **Your plugins**.
3. **Comprova que està activada:** l'interruptor de la skill a **Customize → Skills** ha d'estar encès.
4. **Prova-la** en una conversa nova, per exemple: *"Dijous vaig a veure l'Ana Ruiz, cap de Compres de Polimers Iberia SL. Prepara'm la visita."* Si vols forçar-la: *"Fes servir la skill visita-client"*.

Disponible als plans Free, Pro, Max, Ultra, Team i Enterprise (a Team i Enterprise l'administrador ha de tenir les skills permeses). Una skill pujada queda al teu compte de claude.ai (web i app d'escriptori); **no** passa automàticament a l'API ni a Claude Code, on s'hauria d'instal·lar a part.

## Personalitzar-les
Obre el `SKILL.md` amb el Bloc de notes, canvia el que vulguis (p. ex. el marge mínim per defecte del 15% a `oferta-preu`), torna a fer el `.zip` de la carpeta (botó dret → Envia a → Carpeta comprimida) i torna-la a pujar. O, més fàcil: demana a Claude "millora la meva skill oferta-preu perquè..." amb la skill skill-creator.

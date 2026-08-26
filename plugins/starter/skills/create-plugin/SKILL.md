---
name: create-plugin
description: >-
  Scaffold or extend a Claude team plugin: create marketplace.json and plugin.json,
  add a skill to an existing plugin, package existing Drive or vault commands into
  skills/<name>/SKILL.md, migrate .claude/commands into a versioned team plugin.
  Triggers: create a Claude plugin, scaffold marketplace.json / plugin.json, add a
  skill to an existing plugin, package existing skills into a plugin, migrate
  Drive/vault commands into a team plugin.
---

# create-plugin

Skill d'équipe pour **créer, étendre ou packager** un plugin Claude Code versionné dans Git.

Références (lire à la demande) :

- [`references/anatomy.md`](references/anatomy.md) — arbre, manifests, champs
- [`references/quality.md`](references/quality.md) — règles qualité, secrets, doublons

## Choisir la branche

| Situation | Branche |
|-----------|---------|
| Aucun repo plugin, partir de zéro | **1 — Nouveau marketplace + plugin** |
| Repo plugin existe, ajouter un process | **2 — Ajouter un skill** |
| Skills déjà dans Drive / vault (`.claude/commands/*.md`) | **3 — Packager l'existant** |

Une seule branche par invocation. Confirmer le cas avec l'utilisateur si ambigu.

---

## Branche 1 — Nouveau marketplace + plugin

### Étapes

1. **Nommer** le marketplace (`team-plugins`), le plugin (`starter` ou nom métier) et le repo Git cible.
2. **Scaffold** l'arbre minimal (voir `references/anatomy.md`) :
   - `.claude-plugin/marketplace.json`
   - `plugins/<plugin>/.claude-plugin/plugin.json`
   - `plugins/<plugin>/skills/` (vide ou premier skill)
   - `README.md`, `LICENSE` (MIT), `.gitignore` (`.env`, `.DS_Store`, `*.key`)
3. **Remplir** `marketplace.json` : `name`, `version`, `description`, `owner`, entrée `plugins[]` avec `source` relatif correct.
4. **Remplir** `plugin.json` : `name` identique à `plugins[].name`, `description`, `author`.
5. **Documenter** dans le README les deux commandes d'install avec `--scope user` et les placeholders à remplacer après fork.

### Critères de fin

- [ ] `marketplace.json` parse en JSON ; `plugins[].source` pointe vers un dossier existant
- [ ] `plugin.json` parse en JSON ; `name` aligné avec le marketplace
- [ ] Arbre conforme à `references/anatomy.md`
- [ ] README contient les commandes `claude plugin marketplace add …` et `claude plugin install … --scope user`
- [ ] Aucun secret dans les fichiers créés (`references/quality.md`)

---

## Branche 2 — Ajouter un skill à un plugin existant

### Étapes

1. **Localiser** le repo : lire `.claude-plugin/marketplace.json` et le `plugin.json` du plugin cible.
2. **Nommer** le skill en kebab-case unique sous `plugins/<plugin>/skills/<nom>/`.
3. **Créer** `SKILL.md` avec frontmatter `name` + `description` (EN, branches déclencheurs distinctes).
4. **Rédiger** le corps FR : étapes ordonnées, critères de fin vérifiables, références disclosed si > ~80 lignes.
5. **Vérifier** qu'aucun skill homonyme n'existe déjà dans le plugin.

### Critères de fin

- [ ] Dossier `skills/<nom>/SKILL.md` créé au bon emplacement
- [ ] Frontmatter `name` correspond au dossier ; `description` en anglais avec branches
- [ ] Un skill = un process d'équipe (`references/quality.md`)
- [ ] Pas de doublon avec un skill Drive/vault portant le même rôle
- [ ] JSON des manifests inchangé sauf si nouveau plugin ajouté au marketplace (alors mettre à jour `plugins[]`)

---

## Branche 3 — Packager des skills Drive / vault existants

### Étapes

1. **Inventorier** les commandes source : `.claude/commands/*.md` (Drive, vault SharePoint, ou copie locale).
2. **Sélectionner** 2–3 process d'équipe prioritaires (pas toute la bibliothèque).
3. **Pour chaque commande retenue** :
   - Créer `plugins/<plugin>/skills/<nom>/SKILL.md`
   - Migrer le contenu utile ; réécrire en étapes + critères de fin
   - Frontmatter : `name` + `description` EN (branches si plusieurs cas)
   - Extraire le détail long vers `references/` si nécessaire
4. **Marquer** la source Drive/vault comme deprecated ou la retirer (une seule source de vérité).
5. **Mettre à jour** le README si de nouveaux skills changent l'onboarding.

### Critères de fin

- [ ] Chaque skill packagé a son `SKILL.md` complet avec frontmatter valide
- [ ] Contenu source revu : pas de secrets, pas de chemins vault client hardcodés
- [ ] Plan de retrait ou deprecation documenté pour chaque commande migrée
- [ ] `references/quality.md` appliqué (doublons, un process par skill)
- [ ] Liste des skills **non** migrés laissée explicitement pour une phase ultérieure

---

## Après toute branche

Proposer à l'utilisateur :

```
claude plugin marketplace add <org>/<repo>
claude plugin install <plugin>@<marketplace> --scope user
```

Tester `/<plugin>:create-plugin` (ex. `/starter:create-plugin`) sur une machine hors vault client.

# Anatomie d'un plugin d'équipe

## Arbre

Un repo = **un marketplace**, `plugins[]` autant de plugins que nécessaire.

```
mon-marketplace/                     ← racine du repo Git
├── .claude-plugin/
│   └── marketplace.json             ← catalogue : name, owner, plugins[]
├── plugins/
│   ├── mon-plugin/                  ← plugin A
│   │   ├── .claude-plugin/
│   │   │   └── plugin.json
│   │   ├── skills/<nom>/SKILL.md    ← process invocable
│   │   ├── agents/<nom>.md          ← sous-agent (optionnel)
│   │   └── hooks/hooks.json         ← scripts sur une action (optionnel)
│   └── autre-plugin/                ← plugin B, même catalogue
│       ├── .claude-plugin/
│       │   └── plugin.json
│       └── skills/
├── README.md
├── LICENSE
└── .gitignore
```

## marketplace.json

| Champ | Rôle |
|-------|------|
| `name` | Identifiant du marketplace (`team-plugins`) — utilisé après `@` à l'install |
| `version` | Semver du catalogue |
| `description` | Résumé humain |
| `owner` | Équipe responsable |
| `plugins[]` | Liste des plugins **de ce repo** — un marketplace, N plugins |
| `plugins[].name` | Identifiant du plugin (`starter`, `ops`, …) |
| `plugins[].source` | Chemin relatif (`./plugins/starter`) |
| `plugins[].category` | Catégorie Claude (`workflow`, `productivity`, …) |

## plugin.json

| Champ | Rôle |
|-------|------|
| `name` | Identifiant du plugin — doit correspondre à `plugins[].name` |
| `description` | Ce que le plugin apporte à l'équipe |
| `author` | Équipe ou personne garante |

## SKILL.md

Frontmatter YAML obligatoire :

```yaml
---
name: mon-skill
description: >
  English one-liner for model discovery — list distinct trigger branches.
---
```

Corps : étapes ordonnées, critères de fin vérifiables, références disclosed si le skill dépasse ~80 lignes.

## Skills, agents, hooks

| | Rôle | Quand |
|---|---|---|
| **Skill** | Process que l'équipe exécute pareil | La sortie doit être identique |
| **Agent** | Sous-tâche, contexte vierge | Déléguer (review, recherche, rôle) |
| **Hook** | Script déclenché par une action | Garde-fou (secrets, frontmatter) au moment où ça arrive |

Agents et hooks sont optionnels. Un plugin d'équipe commence souvent par des skills seuls.

## Install

```
claude plugin marketplace add <org>/<repo>          # une fois
claude plugin install <plugin>@<marketplace> --scope user
```

Chaque plugin du catalogue s'installe séparément. Après fork : remplacer org/repo, marketplace name et plugin names partout.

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
│   │   ├── commands/<nom>.md        ← slash command (optionnel)
│   │   ├── agents/<nom>.md          ← sous-agent (optionnel)
│   │   ├── hooks/
│   │   │   ├── hooks.json           ← entrypoint (obligatoire si hooks)
│   │   │   └── scripts/…            ← scripts appelés par hooks.json
│   │   └── .mcp.json                ← MCP, racine du plugin (optionnel)
│   └── autre-plugin/                ← plugin B, même catalogue
│       ├── .claude-plugin/
│       │   └── plugin.json
│       └── skills/
├── README.md
├── LICENSE
└── .gitignore
```

Tous les composants (`skills/`, `commands/`, `agents/`, `hooks/`, `.mcp.json`) sont à la **racine du plugin**, pas dans `.claude-plugin/`.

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

## Composants du plugin

| | Fichier | Rôle |
|---|---|---|
| **Skill user-invoked** | `skills/<nom>/SKILL.md` + `disable-model-invocation: true` | Process d'équipe. L'humain tape `/<plugin>:<skill>`. **Défaut.** |
| **Skill model-invoked** | même fichier, sans le flag | Le modèle peut l'attraper tout seul. Rare. |
| **Command** | `commands/<nom>.md` | Slash plat, sans `references/`. Ne pas y mettre un process d'équipe. |
| **Agent** | `agents/<nom>.md` | Sous-tâche, contexte vierge |
| **Hook** | `hooks/hooks.json` | Entrypoint : événements → scripts à côté |
| **MCP** | `.mcp.json` | Connecteurs, à la racine du plugin |

Tout sauf un premier skill est optionnel. Ne pas créer de dossier `hooks/` sans `hooks.json`.

## Install

```
claude plugin marketplace add <org>/<repo>          # une fois
claude plugin install <plugin>@<marketplace> --scope user
```

Chaque plugin du catalogue s'installe séparément. Après fork : remplacer org/repo, marketplace name et plugin names partout.

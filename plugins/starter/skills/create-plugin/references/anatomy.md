# Anatomie d'un plugin d'équipe

## Arbre minimal

```
mon-marketplace/                     ← racine du repo Git
├── .claude-plugin/
│   └── marketplace.json             ← catalogue : name, version, owner, plugins[]
├── plugins/
│   └── mon-plugin/
│       ├── .claude-plugin/
│       │   └── plugin.json          ← identité : name, description, author
│       └── skills/
│           └── mon-skill/
│               ├── SKILL.md         ← process invocable (/mon-skill)
│               └── references/      ← (optionnel) docs consultées à la demande
│                   └── ...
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
| `plugins[]` | Liste des plugins hébergés dans ce repo |
| `plugins[].name` | Identifiant du plugin |
| `plugins[].source` | Chemin relatif vers le dossier plugin (`./plugins/starter`) |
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

## Install (rappel)

```
claude plugin marketplace add <org>/<repo>
claude plugin install <plugin>@<marketplace> --scope user
```

Après fork : remplacer org/repo, marketplace name et plugin name partout (README, settings, docs internes).

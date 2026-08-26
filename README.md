# Claude Plugin Starter — équipe

Template public pour structurer, installer et maintenir un **plugin d'équipe** Claude Code. Forker ce repo, le renommer, puis ajouter vos process métier en skills versionnés.

## 1. Pourquoi un plugin ?

Les skills dans le Drive ou SharePoint sont éditables par tous : copies divergentes, personne ne sait quelle version tourne. Un **plugin** est une **source de vérité** versionnée dans Git : même sortie pour toute l'équipe, mises à jour contrôlées.

## 2. Anatomie

```
.claude-plugin/marketplace.json    ← catalogue (nom du marketplace, liste des plugins)
plugins/<nom>/
  .claude-plugin/plugin.json       ← identité du plugin
  skills/<nom-skill>/SKILL.md      ← un process d'équipe par skill
```

Le marketplace référence un ou plusieurs plugins ; chaque plugin contient des skills invocables (`/nom-skill`).

## 3. Installer

Sur une machine de test **hors vault client** :

```
claude plugin marketplace add go-silex/claude-plugin-starter
claude plugin install starter@team-plugins --scope user
```

`--scope user` installe pour votre compte, sans toucher au vault d'entreprise. Vérifiez que `/create-plugin` répond.

Après fork : remplacez `go-silex/claude-plugin-starter`, `team-plugins` et `starter` par vos identifiants.

## 4. Public vs privé + GitHub Connect

- **Public** (ce repo) = pédagogie et template. Pas vos process clients.
- **Privé** (votre fork) = plugin métier VU. Git obligatoire pour les plugins : repo privé + connecteur Git / GitHub Connect (DSI) si le vault reste SharePoint.

## 5. Créer ou packager des skills

Demandez à Claude : **`/create-plugin`**. Le skill guide trois cas :

1. Nouveau marketplace + plugin from scratch
2. Ajouter un skill à un plugin existant
3. Packager des skills Drive/vault (`.claude/commands/*.md` → `skills/<name>/SKILL.md`)

Commencez par **2–3 skills d'équipe**, pas toute la bibliothèque.

## 6. Maintenir

- **1 owner** par plugin (revue, merge, releases)
- Changements via **PR**, pas d'édition directe sur main
- **Auto-update** : l'équipe récupère les versions sans recopier à la main
- **Revue mensuelle** : retirer les skills mortes ou doublons Drive

Un plugin sans owner pourrit.

## 7. Frontière équipe vs perso

| Équipe (plugin) | Perso (hors plugin) |
|-----------------|---------------------|
| Deux personnes doivent produire **la même sortie** | Préférences, raccourcis, expérimentations |
| Process validé, versionné | Pas de drift collectif |

En cas de doute : si un collègue doit obtenir le même résultat, ça va dans le plugin.

## 8. Onboarding équipe

Pour pré-installer le marketplace sur les postes (comme Academy s3-m01), ajoutez dans `.claude/settings.json` du projet ou du repo template :

```json
{
  "enabledPlugins": {
    "starter@team-plugins": true
  },
  "extraKnownMarketplaces": {
    "team-plugins": {
      "source": { "source": "github", "repo": "go-silex/claude-plugin-starter" },
      "autoUpdate": true
    }
  }
}
```
Adaptez `name` et `source` après fork. Les nouveaux arrivants n'ont plus qu'à `claude plugin install <plugin>@<marketplace> --scope user`.

---

Licence MIT · Template [go-silex/claude-plugin-starter](https://github.com/go-silex/claude-plugin-starter)

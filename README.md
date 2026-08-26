# Claude Plugin Starter — équipe

Template public pour structurer, installer et maintenir un **plugin d'équipe** Claude Code. Forker ce repo, le renommer, puis ajouter vos process métier en skills versionnés.

## 1. Pourquoi un plugin ?

Les skills dans le Drive ou SharePoint sont éditables par tous : copies divergentes, personne ne sait quelle version tourne. Un **plugin** est une **source de vérité** versionnée dans Git : même sortie pour toute l'équipe, mises à jour contrôlées.

## 2. Anatomie

Un **repo Git** = un **marketplace** (un `marketplace.json`). Dedans, **plusieurs plugins**. Chaque plugin suit l'arbre Claude Code :

```
.claude-plugin/marketplace.json
plugins/
  starter/                           ← plugin A
    .claude-plugin/plugin.json
    skills/<nom>/SKILL.md            ← process d'équipe (défaut : user-invoked)
    agents/<nom>.md                  ← sous-agent (optionnel)
    hooks/hooks.json                 ← entrypoint des hooks (optionnel)
    .mcp.json                        ← connecteurs MCP, racine du plugin (optionnel)
  autre-plugin/                      ← plugin B, même marketplace
    .claude-plugin/plugin.json
    skills/…
```

Process d'équipe = **skill** avec `disable-model-invocation: true`, pas un fichier dans `commands/`. L'humain tape `/<plugin>:<skill>` ; le modèle ne le lance pas tout seul. `commands/` = slash plat, sans dossier `references/` — à éviter pour un process partagé.

`hooks/hooks.json` est l'entrypoint : les scripts vivent à côté (`hooks/scripts/…`), pas un dossier libre.

On ajoute le marketplace **une fois**. Chaque plugin s'installe à part : `claude plugin install starter@team-plugins`, puis `autre-plugin@team-plugins`.

## 3. Installer

Sur une machine de test **hors vault client** :

```
claude plugin marketplace add go-silex/claude-plugin-starter
claude plugin install starter@team-plugins --scope user
```

`--scope user` installe pour votre compte, sans toucher au vault d'entreprise. Vérifiez que **`/starter:create-plugin`** répond (les skills de plugin sont namespacées : `/<plugin>:<skill>`).

Après fork : remplacez `go-silex/claude-plugin-starter`, `team-plugins` et `starter` par vos identifiants. Le slash devient `/<votre-plugin>:create-plugin`.

## 4. Public vs privé + GitHub Connect

- **Public** (ce repo) = pédagogie et template. Pas vos process clients.
- **Privé** (votre fork) = vos process métier. Git obligatoire pour les plugins : repo privé + connecteur Git / GitHub Connect (DSI) si le vault reste SharePoint.

## 5. Créer ou packager des skills

Demandez à Claude : **`/starter:create-plugin`**. Le skill guide trois cas :

1. Nouveau marketplace + plugin from scratch
2. Ajouter un skill à un plugin existant
3. Packager des skills Drive/vault (`.claude/commands/*.md` → `skills/<name>/SKILL.md`)

Commencez par **2–3 skills d'équipe**, pas toute la bibliothèque.

## 6. Maintenir

- **1 owner** par plugin (revue, merge, releases)
- Changements via **PR**, pas d'édition directe sur main
- **`version`** dans `plugin.json` **et** dans l'entrée `plugins[]` du marketplace (`"version": "1.0.0"`). Les utilisateurs ne reçoivent la mise à jour que si ce champ change : bumper à chaque release (1.0.1, 1.1.0…).
- **Auto-update** : l'équipe récupère les versions sans recopier à la main
- **Revue mensuelle** : retirer les skills mortes ou doublons Drive

Sans owner, plus personne ne relit : le plugin cesse d'être une source de vérité.

## 7. Frontière équipe vs perso

| Équipe (plugin) | Perso (hors plugin) |
|-----------------|---------------------|
| Deux personnes doivent produire **la même sortie** | Préférences, raccourcis, expérimentations |
| Process validé, versionné | Pas de drift collectif |

En cas de doute : si un collègue doit obtenir le même résultat, ça va dans le plugin.

## 8. Onboarding équipe

Pour pré-installer le marketplace sur les postes, ajoutez dans `.claude/settings.json` du projet :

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

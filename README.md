# Skillify · créer un plugin d’équipe

Vous préparez le même point chaque lundi ? Montrez à **Skillify** un exemple anonymisé, les corrections que vous apportez et ce qui vous fait dire « c’est prêt ». Il transforme cette méthode en skill réutilisable dans Claude Code, Codex et OMP. Il peut aussi améliorer un skill existant ou regrouper des procédures dans un plugin.

> Chaque lundi, je compte les actions en retard, je reprends le modèle du comité et je prépare le point pour relecture. Fais-en un skill pour l’équipe. Le modèle reste chez la communication. Personne ne doit être relancé.

## [Unkillable Skill Standard](plugins/starter/skills/skillify/references/standard.md)

Un collègue doit pouvoir refaire le travail sans votre historique de chat. `skillify` part d’une exécution réussie et de ses corrections, vous interroge sur les choix métier, cherche un équivalent au catalogue, puis sépare la méthode de ce qui change d’une équipe à l’autre.

Le standard pose sept questions, sans imposer sept rubriques. Pour distribuer un skill d’équipe, préparez sa fiche `SKILL.md` avec une ligne `**Prérequis :**` ou `**Needs:**` et ses [quatre essais](examples/point-actions/evals/cases.json) dans `evals/cases.json`. Les références, scripts et ressources techniques sont facultatifs. Pour migrer une fiche existante, ajoutez ces prérequis et essais **avant** de lancer `init` ou `check`.

L’entretien et la rédaction ne demandent aucun langage installé. Avant d’ajouter un script sur les postes métier, vérifiez si l’assistant ou un connecteur autorisé suffit. Sinon, choisissez un moteur déjà disponible et justifiez les dépendances. Les outils de maintenance ci-dessous ne sont pas des prérequis pour tous les skills créés.

## Où mettre quoi ?

| Ce qui change | Qui le maintient | Où |
|---|---|---|
| Le calcul du retard et les étapes de contrôle | Équipe qui maintient le plugin | Skill et script dans Git, revus par PR |
| La présentation du comité | Communication | Modèle unique dans Drive, SharePoint ou un dossier métier |
| Les actions, les dates et les responsables | Équipe opérationnelle | Registre métier consulté avec les droits de l’utilisateur |
| La référence du modèle et la destination du brouillon | Responsable du projet | Instructions du projet, hors du plugin public |
| La diffusion du résultat | Auteur | Après validation de la version et des destinataires, via le connecteur choisi |

Le modèle peut changer sans livraison de code. Le calcul peut évoluer pour toute l’équipe sans modifier les documents. Un connecteur MCP donne accès à un outil ; il ne remplace ni la procédure ni l’accord de diffusion. [Forge](https://github.com/go-silex/unkill-forge) est un exemple de destination pour un livrable HTML, pas un prérequis.

## Installer le starter

Choisissez la commande de votre outil. Pour tester une branche locale avant diffusion, remplacez `go-silex/claude-plugin-starter` par le chemin absolu de votre copie. Après installation, ouvrez une nouvelle session dans le dossier du projet.

**Claude Code**

```sh
claude plugin marketplace add go-silex/claude-plugin-starter
claude plugin install starter@team-plugins --scope user
```

Utilisez `/starter:skillify`. La commande `/starter:create-plugin` reste disponible pour démarrer directement le parcours de création ou de migration.

**Codex**

```sh
codex plugin marketplace add go-silex/claude-plugin-starter
codex plugin add starter@team-plugins
```

Tapez `$` puis sélectionnez `starter:skillify` dans le menu. Dans ChatGPT, vérifiez séparément les skills et connecteurs disponibles dans votre espace de travail.

**OMP**

```sh
omp plugin marketplace add go-silex/claude-plugin-starter
omp plugin install starter@team-plugins
```

Utilisez `/skill:skillify`. Pour vérifier la découverte depuis le projet, consultez `omp skill list`.

## Essayer sans compte ni connecteur

Depuis un clone du dépôt, vérifiez `python3 --version` (3.7+ sans paquet tiers). Sous Windows, si `py -3 --version` convient, utilisez `py -3` à la place de `python3`. Les commandes ci-dessous sont en syntaxe shell. Le générateur et l’exemple de calcul CSV utilisent chacun Python ; le plugin généré n’impose pas Python aux procédures rédactionnelles. Aucun appel réseau, aucune donnée réelle. Le dossier `demo-equipe` ne doit pas déjà exister.

```sh
outil=plugins/starter/skills/skillify/scripts/plugin.py
python3 "$outil" check-skill examples/point-actions
python3 "$outil" init demo-equipe --marketplace equipe --plugin pilotage \
  --owner 'Équipe opérations' --description 'Préparer un comité' \
  --skill examples/point-actions
python3 "$outil" check demo-equipe
python3 demo-equipe/plugins/pilotage/skills/point-actions/scripts/bilan.py examples/actions.csv 2026-03-05
```

Résultat : `2026-03-05 | total : 4 | ouvertes : 3 | en retard : 1 | closes : 1`. Une action qui arrive à échéance le jour du comité n’est pas encore en retard. Le script ne renvoie que les comptes ; l’assistant prépare le texte et suit le modèle que vous lui indiquez.

[L’exemple](examples/point-actions/SKILL.md) reste hors du plugin `starter` : l’installer n’ajoute pas de procédure de comité à tous vos assistants. `init` crée les catalogues et manifestes, puis copie **tout le dossier** du skill fourni. Inspectez-le avant la copie. Ne placez pas de données réelles dans le dossier du skill. Le nouvel arbre est indépendant, sans dépôt Git distant ni licence imposée.

## Concevoir et maintenir vos skills

- **[Skillify](plugins/starter/skills/skillify/SKILL.md)** : un résultat invocable par skill. Une variante propre à un client devient une entrée du projet. Les opérations répétitives passent dans un script ; le modèle ne lit que les références utiles au cas présent.
- **[Déclenchement](plugins/starter/skills/skillify/references/activation.md)** : choisir entre compréhension d’une demande naturelle et commande exclusivement manuelle. Les réglages manuels sont propres à chaque outil.
- **[Distribution](plugins/starter/skills/skillify/references/architecture.md)** : ajouter un skill, créer un plugin ou migrer des procédures sans déplacer les modèles métier. Pour des processus confidentiels, créez un dépôt privé distinct et limitez les accès. Utilisez vos propres identifiants de catalogue et de plugin.
- **[Évaluation](plugins/starter/skills/skillify/references/evaluation.md)** : essayer des demandes pertinentes et des demandes proches qui doivent rester hors périmètre, comparer le résultat avec et sans le skill. Ne confondez pas la taille des descriptions avec le nombre de tokens consommés.

### Vérifier avant une PR

`bash scripts/check.sh` vérifie le starter, génère un plugin temporaire et exerce son script ainsi que les cas de refus. Le même contrôle tourne sur GitHub Actions. Pour un dépôt créé avec le générateur, exécutez `python3 "$outil" check <chemin-du-dépôt>` depuis cette copie du starter.

`check` vérifie les conventions de ce starter : catalogues, manifestes, versions et profil portable d’équipe. Utilisez un nom de catalogue commun aux trois outils (`acme-ops`, pas `acme.ops`). Le catalogue Codex utilise `AVAILABLE` et `ON_INSTALL`. Isolez les réglages propres à un hôte, y compris `agents/openai.yaml`, dans les [exports dédiés](plugins/starter/skills/skillify/references/activation.md).

`check-skill <dossier>` contrôle un skill seul, repère les commandes locales usuelles d’après les extensions des scripts et affiche les essais à réaliser. Il ne valide ni la version ni les droits sur les postes cibles et n’exécute aucun fichier du skill examiné.

Faites essayer la demande attendue, l’intention voisine, le changement d’équipe et le cas bloquant. Contrôlez séparément la découverte, le résultat et l’absence d’action non autorisée. Un contrôle de structure réussi ne remplace pas ces essais.

Confiez la revue à un responsable du plugin. Lors d’une mise à jour, alignez les versions des manifestes et de l’entrée de catalogue versionnée, testez dans un profil distinct, puis informez l’équipe de la version à installer. L’ajout d’un plugin à un catalogue ne le rend pas privé.

## Références de conception

[Agent Skills](https://agentskills.io/skill-creation/best-practices) · [Anthropic : tester le déclenchement](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) · [OpenAI : séparer scripts et références](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md) · [Hermes : limiter le coût du catalogue](https://github.com/NousResearch/hermes-agent/blob/main/optional-skills/software-development/hermes-agent-skill-authoring/SKILL.md) · [Exemples de skills prêts à l’emploi](https://github.com/go-silex/unkillable-skills)

[Licence MIT](LICENSE)

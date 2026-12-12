# Décider qui déclenche le travail

**Détection naturelle** si l’utilisateur décrit un résultat qu’il doit pouvoir obtenir sans connaître le nom de la procédure. **Invocation manuelle** s’il choisit le moment du rituel, si un faux départ est coûteux ou si la procédure est réservée à une commande. Rendre un travail détectable ne donne aucun droit d’écriture.

## Détection naturelle

Écris la description en reprenant les mots qui discriminent cette demande dans le catalogue. Le début doit fonctionner même s’il est tronqué. Vise moins de 250 caractères, pas un quota à remplir. Relis seulement le nom et la description avec les deux skills les plus proches : peut-on décider lequel ouvrir ?

- Trop large : « Gère les tâches et la productivité. »
- Spécifique : « Prépare le point des actions en retard pour une réunion à partir d’un export daté. Ne crée pas de tâche et ne relance personne. »
- « Qu’est-ce qui a glissé depuis le dernier comité ? Voici le CSV. » doit suffire sans mot-clé imposé. « Relance les responsables du dernier comité » relève d’une autre action.

## Invocation manuelle

Une phrase « uniquement sur demande » ne désactive pas la découverte. Utilise le réglage de la cible et **ne distribue pas en parallèle** une version détectable de la même procédure.

| Cible | À livrer pour un usage strictement manuel | Essai explicite |
|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill) | `disable-model-invocation: true` dans le frontmatter de la variante Claude. Pour une entrée de menu courte de plugin, `commands/<nom>.md` accepte aussi ce champ. | `/<plugin>:<nom>` |
| [Codex](https://developers.openai.com/codex/skills) | Dans le dossier du skill, ajouter `agents/openai.yaml` avec le réglage ci-dessous. | Taper `$` et sélectionner `<plugin>:<nom>` pour un plugin, `<nom>` pour un skill autonome. |
| [OMP](https://omp.sh/docs/skills) | Pour un skill de projet `.omp/skills/<nom>/SKILL.md`, ajouter `hide: true` dans le frontmatter. Pour un simple raccourci, préférer un modèle de prompt. | `/skill:<nom>` pour le skill de projet |

```yaml
policy:
  allow_implicit_invocation: false
```

Ces options ne sont pas un champ universel du format [Agent Skills](https://agentskills.io/specification). Le répertoire partagé `plugins/<plugin>/skills/` du starter est réservé aux entrées portables détectables. Pour éviter qu’une configuration propre à un hôte y masque le skill, le profil partagé exclut tout `agents/openai.yaml`, même purement descriptif. Conserve ce fichier dans l’export Codex. Ne le supprime pas d’un skill manuel pour le faire passer en mode détectable.

Pour une procédure manuelle sur plusieurs outils, conserve une source commune hors des dossiers découverts. Génère les variantes dans des exports séparés pour les cibles demandées, avec les fichiers de support et leurs chemins relatifs. Vérifie les deux essais sur chaque cible : la demande naturelle seule ne démarre rien, la commande explicite fonctionne. Si une cible ne permet pas de le prouver, indique-la comme non validée ; n’active pas la procédure par défaut.

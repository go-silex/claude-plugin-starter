# Règles qualité — skills d'équipe

## Invocation (défaut)

Un process d'équipe est un **skill user-invoked**, pas une `commands/*.md`.

```yaml
---
name: kebab-case-unique
description: One-line summary a human reads in the slash menu.
disable-model-invocation: true
---
```

- L'humain tape `/<plugin>:<skill>`. Le modèle ne l'appelle pas tout seul : zéro charge de contexte tant qu'on ne l'invoque pas, et personne ne lance le process par accident.
- `description` = une ligne pour un humain. Pas de liste de triggers.
- **Model-invoked** (omettre `disable-model-invocation`) seulement si le modèle peut utilement l'attraper tout seul. Test : _le modèle irait-il chercher ça sans qu'on le lui demande ?_ Sinon, user-invoked.
- `commands/` : slash plat, sans `references/` ni dossier. Ne pas y mettre un process d'équipe.

## Un skill = un process d'équipe

- Un skill couvre **un** process reproductible (ex. « ouvrir une PR client », pas « tout le delivery »).
- Si deux personnes doivent obtenir la même sortie → skill d'équipe dans le plugin.
- Préférences perso → hors plugin.

## Secrets et données sensibles

- Aucun token, mot de passe, URL interne non publique dans le repo.
- Référencer des variables d'environnement ou le vault, jamais les valeurs.

## Pas de doublon Drive + plugin

- Migrer un skill Drive → plugin : **retirer** la copie Drive ou la marquer deprecated.
- Une seule source de vérité par process.

## Critères de fin vérifiables

Chaque branche du skill se termine par une checklist binaire :

- [ ] Fichiers créés aux bons chemins
- [ ] `marketplace.json` et `plugin.json` valides JSON, `version` alignée
- [ ] `name` cohérents entre manifests et dossiers
- [ ] SKILL.md avec frontmatter `name` + `description` + invocation tranchée
- [ ] README mis à jour si install ou onboarding change
- [ ] Aucun secret committé

## Revue avant merge

- Owner lit le diff : le skill produit-il la même sortie pour deux exécuteurs ?
- Supprimer le skill mort plutôt que le laisser diverger.

# Règles qualité — skills d'équipe

## Description (frontmatter)

- **Anglais**, model-facing : une branche déclencheur par cas distinct (nouveau plugin, ajouter skill, packager existant).
- Front-load le premier mot du domaine (`plugin`, `scaffold`, `package`).
- Le corps du skill peut rester en français.

## Un skill = un process d'équipe

- Un skill couvre **un** process reproductible (ex. « ouvrir une PR client », pas « tout le delivery »).
- Si deux personnes doivent obtenir la même sortie → skill d'équipe dans le plugin.
- Préférences perso → hors plugin.

## Frontmatter minimal

```yaml
name: kebab-case-unique
description: >
  English triggers only. One branch per distinct use case.
```

Pas d'autres clés sauf besoin explicite (`disable-model-invocation: true` pour skills main-only).

## Secrets et données sensibles

- Aucun token, mot de passe, URL interne non publique dans le repo.
- Référencer des variables d'environnement ou le vault, jamais les valeurs.

## Pas de doublon Drive + plugin

- Migrer un skill Drive → plugin : **retirer** la copie Drive ou la marquer deprecated.
- Une seule source de vérité par process.

## Critères de fin vérifiables

Chaque branche du skill se termine par une checklist binaire :

- [ ] Fichiers créés aux bons chemins
- [ ] `marketplace.json` et `plugin.json` valides JSON
- [ ] `name` cohérents entre manifests et dossiers
- [ ] SKILL.md avec frontmatter `name` + `description`
- [ ] README mis à jour si install ou onboarding change
- [ ] Aucun secret committé

## Revue avant merge

- Owner lit le diff : le skill produit-il la même sortie pour deux exécuteurs ?
- Supprimer le skill mort plutôt que le laisser diverger.

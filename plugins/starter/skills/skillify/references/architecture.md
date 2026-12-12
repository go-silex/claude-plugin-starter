# Distribuer un plugin d’équipe

Une équipe peut installer un plugin indépendamment des autres. Un catalogue regroupe plusieurs plugins ; il ne cloisonne pas la lecture du dépôt. Si les procédures elles-mêmes sont confidentielles, limite l’accès au dépôt source. Les droits sur les données restent contrôlés par les outils métier.

Dans les commandes, `outil` désigne le chemin absolu de `scripts/plugin.py` dans le dossier du skill `skillify`. Vérifie `python3 --version` (3.7+ sans paquet tiers) sur le poste de maintenance. Sous Windows, si `py -3 --version` fournit la bonne version, utilise `py -3` à la place de `python3`. Ne suppose pas que l’utilisateur travaille dans le dossier d’installation.

## Nouveau dépôt

Le nom du catalogue doit convenir aux trois outils : 1 à 64 lettres ASCII ou chiffres, avec des tirets uniquement à l’intérieur. Par exemple `acme-ops`, pas `acme.ops` ni `acme_ops`. Garde aussi `plugin@catalogue` dans la limite de 128 caractères.

1. Confirme le propriétaire, le catalogue, le nom du plugin et son premier usage réel. Prépare le dossier du premier skill portable hors du dépôt cible, avec sa fiche et ses [essais](evaluation.md). Examine **tout** ce qui sera copié, y compris les exemples. Ne reprends pas de fichier client, de sauvegarde ou de configuration de poste.
2. Depuis le répertoire de travail, crée le dépôt dans un chemin **inexistant**. Exemple avec un skill `point-actions` déjà prêt :

```sh
python3 "$outil" init ./outils-equipe --marketplace equipe --plugin pilotage \
  --owner "Équipe opérations" --description "Préparer les réunions de pilotage" \
  --skill ./point-actions
python3 "$outil" check ./outils-equipe
```

3. Indique comment installer depuis la source choisie, essayer le premier skill et résoudre ses entrées. Laisse le choix de la licence, de la visibilité et de la mise en ligne au propriétaire. `init` ne publie pas de dépôt.

## Dépôt existant

Lis ses conventions et ses catalogues. Garde les identifiants déjà installés. Ajoute le skill dans `plugins/<plugin>/skills/<nom>/`, après avoir écarté les homonymes. Ajouter un skill à un plugin déjà déclaré ne crée pas une nouvelle entrée dans les catalogues.

Pour un nouveau plugin, prends un plugin voisin comme exemple de **structure**. Déclare la même cible dans les deux catalogues et fournis les trois manifestes. Le starter utilise :

| Consommateur | Catalogue à la racine | Dans `plugins/<plugin>/` |
|---|---|---|
| Claude Code | `.claude-plugin/marketplace.json`, `source` relative | `.claude-plugin/plugin.json` |
| Codex | `.agents/plugins/marketplace.json`, `source.path` local | `.codex-plugin/plugin.json` |
| OMP | catalogue Claude, sans deuxième catalogue divergent | `plugin.json` standard et `package.json` |

Aligne les noms et versions pour le prochain changement distribué. Exécute `python3 "$outil" check <dépôt>` pour ce format. Pour un autre format, utilise son validateur natif plutôt que d’imposer cette arborescence. Contrôle le chargement dans un profil de test avant diffusion.

## Migration depuis un dossier partagé ou des commandes

Choisis une procédure représentative et compare le résultat sur un cas anonymisé. Migre la méthode, pas le dossier. L’équipe métier conserve dans Drive ou SharePoint la charte et les modèles qu’elle édite. Le projet précise où lire ces ressources et où déposer un brouillon ; ce ne sont pas des constantes du plugin.

Exemple : le rôle « modèle du comité » pointe vers le document entretenu par la communication. Le skill lit la dernière version, renseigne une **sortie distincte** et la fait relire. Si le propriétaire choisit une publication via Forge ou un autre MCP, confirme l’export exact, l’audience actuelle et visée et, pour une mise à jour, la révision de référence. Vérifie le résultat avant de remettre l’URL. Un nouveau lien de partage demande son propre accord.

Après validation par les utilisateurs, propose au propriétaire d’archiver l’ancienne procédure avec un renvoi vers la nouvelle. Ne déplace ni le modèle ni les anciennes commandes de ta propre initiative. Liste ce qui reste à migrer.

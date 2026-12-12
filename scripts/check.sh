#!/usr/bin/env bash
# Contrôle du starter, puis de ce qu'une équipe reçoit après génération.
set -euo pipefail
cd "$(dirname "$0")/.."
outil="$PWD/plugins/starter/skills/skillify/scripts/plugin.py"
python3 "$outil" check .

essai=$(cd "$(mktemp -d)" && pwd)
trap 'rm -rf "$essai"' EXIT
cible="$essai/équipe test"
creer() {
  (cd examples/point-actions && python3 "$outil" init "$cible" --marketplace equipe --plugin pilotage \
    --owner 'Équipe opérations' --description 'Préparer un comité' --skill .)
}
creer
python3 "$outil" check "$cible"

# Une seconde création ne doit pas écraser le travail de l'équipe.
skill="$cible/plugins/pilotage/skills/point-actions"
printf '\nConsigne de test.\n' >> "$skill/SKILL.md"
if creer 2> "$essai/erreur"; then
  echo 'Destination existante acceptée' >&2; exit 1
fi
grep -qx 'Consigne de test.' "$skill/SKILL.md"

# Une échéance le jour même ne compte pas comme un retard ; une action close non plus.
bilan=(python3 "$skill/scripts/bilan.py")
"${bilan[@]}" examples/actions.csv 2026-03-05 | grep -Fx '2026-03-05 | total : 4 | ouvertes : 3 | en retard : 1 | closes : 1'
cp examples/actions.csv "$essai/doublon.csv"
sed -n '2p' examples/actions.csv >> "$essai/doublon.csv"
if "${bilan[@]}" "$essai/doublon.csv" 2026-03-05 2> "$essai/erreur"; then
  echo 'Le bilan compte une action en double' >&2; exit 1
fi
grep -q 'en double' "$essai/erreur"

# Une politique mal orthographiée empêche Codex de lire le catalogue.
catalogue="$cible/.agents/plugins/marketplace.json"
cp "$catalogue" "$essai/catalogue"
sed 's/"AVAILABLE"/"AVAILBLE"/' "$essai/catalogue" > "$catalogue"
if python3 "$outil" check "$cible" 2> "$essai/erreur"; then
  echo 'Politique Codex incorrecte acceptée' >&2; exit 1
fi
mv "$essai/catalogue" "$catalogue"

# Un réglage propre à un hôte dans une source commune doit être signalé.
awk 'NR == 2 { print "disable-model-invocation: true" } { print }' examples/point-actions/SKILL.md > "$skill/SKILL.md"
if python3 "$outil" check "$cible" 2> "$essai/erreur"; then
  echo 'En-tête non portable accepté' >&2; exit 1
fi

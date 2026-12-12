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
python3 "$outil" check-skill "$cible/plugins/pilotage/skills/point-actions"

# Une procédure sans prérequis ou dont les essais sont inutilisables ne doit
# pas produire un catalogue, même partiel.
cp -R examples/point-actions "$essai/"
incomplet="$essai/point-actions"
refuser() {
  if python3 "$outil" init "$essai/refus" --marketplace equipe --plugin pilotage \
      --owner 'Équipe opérations' --description 'Préparer un comité' --skill "$incomplet" 2> "$essai/erreur"; then
    echo "Skill incomplet accepté : $1" >&2; exit 1
  fi
  grep -Fq "$1" "$essai/erreur"
  test ! -e "$essai/refus"
}
sed '/^\*\*Prérequis/d' examples/point-actions/SKILL.md > "$incomplet/SKILL.md"
refuser 'prérequis'
cp examples/point-actions/SKILL.md "$incomplet/"
mv "$incomplet/evals/cases.json" "$essai/cas"
refuser 'cases.json'
printf '{}\n' > "$incomplet/evals/cases.json"
refuser 'cas requis'
python3 - "$essai/cas" "$incomplet/evals/cases.json" <<'PY'
import json, sys
from pathlib import Path
src, out = map(Path, sys.argv[1:])
cases = json.loads(src.read_text(encoding="utf-8"))
cases["exclude"]["prompt"] = cases["trigger"]["prompt"]
out.write_text(json.dumps(cases), encoding="utf-8")
PY
refuser 'demande dupliquée'

# Une variante manuelle ne doit pas masquer le skill sur un seul des hôtes.
cp examples/point-actions/evals/cases.json "$incomplet/evals/"
mkdir "$incomplet/agents"
printf 'policy:\n  allow_implicit_invocation: false\n' > "$incomplet/agents/openai.yaml"
refuser 'agents/openai.yaml'
if python3 "$outil" check-skill "$incomplet" 2> "$essai/erreur"; then
  echo 'Variante manuelle déclarée portable' >&2; exit 1
fi

# Codex refuse les points dans le nom du catalogue, même si les noms concordent.
if python3 "$outil" init "$essai/refus" --marketplace acme.ops --plugin pilotage \
    --owner 'Équipe opérations' --description 'Préparer un comité' --skill examples/point-actions 2> "$essai/erreur"; then
  echo 'Catalogue non installable créé' >&2; exit 1
fi
test ! -e "$essai/refus"
cp -R "$cible" "$essai/catalogue-incompatible"
for host in .claude-plugin .agents/plugins; do
  sed 's/"equipe"/"acme.ops"/g' "$cible/$host/marketplace.json" > "$essai/catalogue-incompatible/$host/marketplace.json"
done
if python3 "$outil" check "$essai/catalogue-incompatible" 2> "$essai/erreur"; then
  echo 'Nom de catalogue non portable accepté' >&2; exit 1
fi
grep -Fq 'marketplace' "$essai/erreur"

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

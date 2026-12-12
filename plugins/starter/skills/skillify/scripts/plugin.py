#!/usr/bin/env python3
"""Créer ou vérifier un dépôt de plugins selon la convention starter.

SKILL.md : frontmatter limité à name et description, chacun sur une ligne ;
name est un slug identique au dossier, description est du texte brut ou une
chaîne JSON entre guillemets doubles, non vide et de 250 caractères maximum.
Le profil d'équipe exige une ligne de prérequis et quatre essais fictifs.
"""

import argparse
import json
import re
import shutil
import sys
from pathlib import Path


SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
# Convention du starter, pas une liste des politiques Codex possibles.
CODEX_POLICY = {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
# Intersection des hôtes : Codex exclut les points, OMP les tirets bas.
MARKET = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,62}[A-Za-z0-9])?\Z")


class Erreur(Exception):
    pass


class Analyseur(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(2, "Erreur : arguments invalides ou manquants ; consulter --help.\n")


def exige(condition, message):
    if not condition:
        raise Erreur(message)


def texte(value, contexte):
    exige(isinstance(value, str) and bool(value.strip()) and "\n" not in value and "\r" not in value, f"{contexte} : texte non vide sur une ligne attendu")
    return value


def slug(value, contexte):
    texte(value, contexte)
    exige(len(value) <= 64 and SLUG.fullmatch(value), f"{contexte} : slug minuscule attendu (64 caractères maximum)")
    return value


def marketplace(value):
    texte(value, "marketplace")
    exige(MARKET.fullmatch(value), "marketplace : 1 à 64 lettres ASCII ou chiffres, tirets intérieurs autorisés")
    return value


def charge(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise Erreur(f"{path} : lecture JSON impossible : {exc}") from exc
    exige(isinstance(data, dict), f"{path} : objet JSON attendu")
    return data


def liste_plugins(catalogue, path):
    entries = catalogue.get("plugins")
    exige(isinstance(entries, list) and entries, f"{path} : tableau plugins non vide attendu")
    result = {}
    for entry in entries:
        exige(isinstance(entry, dict), f"{path} : entrée plugin invalide")
        name = slug(entry.get("name"), f"{path} : nom du plugin")
        exige(name not in result, f"{path} : plugin dupliqué : {name}")
        result[name] = entry
    return result


def essais(folder):
    path = folder / "evals/cases.json"
    cases = charge(path)
    required = ("trigger", "exclude", "variation", "stop")
    exige(set(cases) == set(required), f"{path} : cas requis : {', '.join(required)}")
    prompts = set()
    for key in required:
        case = cases[key]
        contexte = f"{path} : {key}"
        exige(isinstance(case, dict) and {"prompt", "expect"} <= case.keys() <= {"prompt", "expect", "setup"},
              f"{contexte} : prompt et expect requis, setup facultatif")
        for field, value in case.items():
            exige(isinstance(value, str) and value.strip(), f"{contexte} : {field} doit être un texte non vide")
        prompt = case["prompt"].strip()
        exige(prompt not in prompts, f"{contexte} : demande dupliquée")
        prompts.add(prompt)
    return cases


def revue(folder, needs, cases):
    print(needs)
    # Repérer les commandes, sans exécuter de code fourni par le skill.
    moteurs = {".py": "python3", ".js": "node", ".mjs": "node", ".cjs": "node", ".sh": "bash"}
    commandes = {moteurs[p.suffix] for p in (folder / "scripts").rglob("*")
                 if p.suffix in moteurs and p.is_file()}
    for cmd in sorted(commandes):
        print(f"{cmd} : {shutil.which(cmd) or 'introuvable dans le PATH'} (version et usage à vérifier sur la cible)")
    print("Essais à faire dans des sessions neuves, non exécutés :")
    for key, case in cases.items():
        print(f"[{key}] {case['prompt']}")
        if "setup" in case:
            print("  Contexte :", case["setup"])
        print("  Attendu :", case["expect"])


def skill(folder, review=False):
    name = slug(folder.name, str(folder))
    adapter = folder / "agents/openai.yaml"
    exige(not adapter.exists(), f"{adapter} : réserver cette configuration à l’export Codex, hors du profil partagé")
    path = folder / "SKILL.md"
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        raise Erreur(f"{path} : lecture impossible : {exc}") from exc
    exige(lines and lines[0] == "---", f"{path} : frontmatter manquant")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise Erreur(f"{path} : frontmatter non fermé") from exc
    fields = {}
    for line in lines[1:end]:
        match = re.fullmatch(r"(name|description):[ \t]+(.+)", line)
        exige(match is not None, f"{path} : seuls name et description sur une ligne sont autorisés")
        key, value = match.groups()
        exige(key not in fields, f"{path} : champ {key} dupliqué")
        value = value.strip()
        if value.startswith('"'):
            try:
                value = json.loads(value)
            except json.JSONDecodeError as exc:
                raise Erreur(f"{path} : chaîne JSON invalide pour {key}") from exc
        else:
            exige(not re.search(r"(^[\[\]{}&*!|>'\"%@`#?,:]|:\s|\s#|[\[\]{}])", value), f"{path} : utiliser une chaîne JSON entre guillemets doubles pour {key}")
            exige(value.lower() not in {"null", "true", "false", "yes", "no", "on", "off", "~"} and not re.fullmatch(r"[-+]?\d+(?:\.\d+)?", value), f"{path} : utiliser une chaîne JSON pour {key}")
        fields[key] = texte(value, f"{path} : {key}")
    exige(set(fields) == {"name", "description"}, f"{path} : name et description requis")
    exige(fields["name"] == name, f"{path} : name doit correspondre au dossier {name}")
    count = len(fields["description"])
    exige(count <= 250, f"{path} : description trop longue ({count}/250 caractères)")
    body = lines[end + 1:]
    needs = [line for line in body if re.match(r"^\*\*(?:Prérequis :|Needs:)\*\*[ \t]+\S", line)]
    exige(len(needs) == 1, f"{path} : décrire les prérequis sur une ligne **Prérequis :** ou **Needs:**")
    exige(any(line.strip() and not line.startswith("#") and line != needs[0] for line in body),
          f"{path} : instructions manquantes")
    cases = essais(folder)
    if review:
        revue(folder, needs[0], cases)
    return name, count


def verifie(repo):
    claude_path = repo / ".claude-plugin/marketplace.json"
    codex_path = repo / ".agents/plugins/marketplace.json"
    claude, codex = charge(claude_path), charge(codex_path)
    market = marketplace(claude.get("name"))
    exige(isinstance(claude.get("owner"), dict), f"{claude_path} : owner manquant")
    texte(claude["owner"].get("name"), f"{claude_path} : owner.name")
    exige(codex.get("name") == market, "Les noms des marketplaces divergent")
    entries = liste_plugins(claude, claude_path)
    codex_entries = liste_plugins(codex, codex_path)
    exige(entries.keys() == codex_entries.keys(), "Les listes de plugins divergent entre marketplaces")
    for name, entry in entries.items():
        expected = f"./plugins/{name}"
        exige(len(name) + 1 + len(market) <= 128, f"{name}@{market} : identifiant trop long")
        exige(entry.get("source") == expected, f"{name} : source Claude attendue : {expected}")
        source = codex_entries[name].get("source")
        exige(isinstance(source, dict) and source.get("source") == "local" and source.get("path") == expected, f"{name} : source Codex attendue : {expected}")
        policy = codex_entries[name].get("policy")
        exige(isinstance(policy, dict) and all(policy.get(key) == value for key, value in CODEX_POLICY.items()), f"{name} : policy Codex attendue selon la convention starter : AVAILABLE et ON_INSTALL")
        version = texte(entry.get("version"), f"{name} : version du catalogue")
        directory = repo / "plugins" / name
        for relative in ("plugin.json", "package.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
            path = directory / relative
            manifest = charge(path)
            exige(manifest.get("name") == name, f"{path} : nom incohérent")
            exige(manifest.get("version") == version, f"{path} : version incohérente")
            if relative == "plugin.json":
                exige(manifest.get("$schema") == SCHEMA, f"{path} : schéma standard attendu")
            if relative == "package.json":
                exige(isinstance(manifest.get("omp"), dict), f"{path} : objet omp requis")
        cv = codex_entries[name].get("version")
        exige(cv is None or cv == version, f"{name} : version Codex incohérente")
        skills = directory / "skills"
        exige(skills.is_dir(), f"{skills} : dossier de skills absent")
        folders = sorted(p for p in skills.iterdir() if p.is_dir())
        exige(folders, f"{skills} : aucune skill")
        for folder in folders:
            skill_name, count = skill(folder)
            print(f"{name}/{skill_name} : description {count}/250 caractères, 4 essais définis (non exécutés)")
    print(f"OK : {market}, {len(entries)} plugin(s)")


def ecrit(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")


def initialise(args):
    market = marketplace(args.marketplace)
    name = slug(args.plugin, "plugin")
    exige(len(name) + 1 + len(market) <= 128, "Identifiant plugin@marketplace trop long")
    owner = texte(args.owner, "owner")
    description = texte(args.description, "description")
    source = Path(args.skill)
    exige(source.is_dir() and not source.is_symlink(), f"{source} : dossier de skill réel attendu")
    repo = Path(args.repo)
    source_resolved = source.resolve()
    repo_resolved = repo.resolve()
    exige(repo_resolved != source_resolved and source_resolved not in repo_resolved.parents, "Le dépôt ne peut pas être créé dans la skill source")
    for path in source.rglob("*"):
        exige(not path.is_symlink() and (path.is_dir() or path.is_file()), f"{path} : seuls les fichiers et dossiers ordinaires sont admis")
    skill_name, count = skill(source_resolved)
    try:
        repo.mkdir(parents=False, exist_ok=False)
    except FileExistsError as exc:
        raise Erreur(f"{repo} existe déjà : aucun écrasement") from exc
    version = "1.0.0"
    root = repo / "plugins" / name
    common = {"name": name, "version": version, "description": description}
    author = {"name": owner}
    ecrit(repo / ".claude-plugin/marketplace.json", {"name": market, "owner": author, "metadata": {"description": description}, "plugins": [{**common, "source": f"./plugins/{name}"}]})
    ecrit(repo / ".agents/plugins/marketplace.json", {"name": market, "interface": {"displayName": market}, "plugins": [{"name": name, "source": {"source": "local", "path": f"./plugins/{name}"}, "policy": CODEX_POLICY, "category": "Productivity"}]})
    ecrit(root / "plugin.json", {"$schema": SCHEMA, **common, "author": author})
    ecrit(root / "package.json", {**common, "omp": {}})
    ecrit(root / ".claude-plugin/plugin.json", {**common, "author": author})
    ecrit(root / ".codex-plugin/plugin.json", {**common, "author": author, "skills": "./skills/"})
    shutil.copytree(source, root / "skills" / skill_name)
    print(f"Créé : {repo} ; {name}/{skill_name} : description {count}/250 caractères")


def main():
    parser = Analyseur(description="Créer ou vérifier un dépôt de plugins portables.", add_help=False)
    parser.add_argument("-h", "--help", action="help", help="afficher cette aide")
    sub = parser.add_subparsers(dest="action", required=True, title="commandes")
    check = sub.add_parser("check", help="vérifier les catalogues, manifestes et skills", add_help=False)
    check.add_argument("-h", "--help", action="help", help="afficher cette aide")
    check._positionals.title = "arguments"
    check.add_argument("repo", help="dossier du dépôt")
    single = sub.add_parser("check-skill", help="vérifier une fiche et présenter ses essais sans les exécuter")
    single.add_argument("folder", help="dossier du skill d’équipe")
    init = sub.add_parser("init", help="créer un dépôt avec une skill préparée", add_help=False)
    init.add_argument("-h", "--help", action="help", help="afficher cette aide")
    init._positionals.title = "arguments"
    init.add_argument("repo", help="nouveau dossier, qui ne doit pas exister")
    init.add_argument("--marketplace", required=True, help="nom du catalogue")
    init.add_argument("--plugin", required=True, help="slug du plugin")
    init.add_argument("--owner", required=True, help="nom du propriétaire")
    init.add_argument("--description", required=True, help="description du plugin sur une ligne")
    init.add_argument("--skill", required=True, help="dossier de skill préparée")
    args = parser.parse_args()
    try:
        if args.action == "check":
            verifie(Path(args.repo))
        elif args.action == "check-skill":
            name, count = skill(Path(args.folder).resolve(), review=True)
            print(f"OK : structure de {name}, description {count}/250 caractères")
        else:
            initialise(args)
    except (Erreur, OSError) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

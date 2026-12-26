# Jarves Personal AI

Une version de démonstration de Jarves, assistant personnel local inspiré de JARVIS. L’interface échange avec un modèle de langage via Ollama et peut consulter un dossier Markdown choisi par l’utilisateur.

## Fonctionnalités

- Chat local avec historique de la session.
- Interface web adaptée à un usage sur PC.
- Interprétation de quelques expressions tunisiennes en arabe et Arabizi.
- Recherche simple dans un dossier Obsidian facultatif.

Cette édition publique simplifie le prototype personnel. La voix, les alertes Gmail et les intégrations de bureau ne sont pas incluses.

## Prérequis

- Python 3.10 ou plus récent.
- [Ollama](https://ollama.com/) installé et démarré.
- Un modèle disponible dans Ollama, par exemple `qwen3:4b`.

## Démarrage

Dans un terminal, depuis ce dossier :

```powershell
ollama pull qwen3:4b
python jarves.py
```

Ouvre http://127.0.0.1:8765 dans ton navigateur. Pour arrêter le serveur, utilise Ctrl+C dans le terminal.

Pour choisir un autre modèle déjà installé, définis la variable `JARVES_MODEL` avant le lancement. Pour activer les notes, définis `JARVES_VAULT` avec le chemin de ton dossier Markdown, puis coche l’option dans l’interface.

```powershell
$env:JARVES_VAULT = 'C:\\chemin\\vers\\mes-notes'
python jarves.py
```

## Architecture

- `jarves.py` — serveur HTTP local, recherche de notes et appel à Ollama.
- `derja.py` — règles de compréhension de certaines phrases tunisiennes.
- `index.html` — interface HTML, CSS et JavaScript.
- `test_jarves.py` — tests des fonctions locales.

## Technologies et références

- [Python](https://www.python.org/)
- [Ollama](https://github.com/ollama/ollama)
- [Qwen](https://github.com/QwenLM/Qwen3)
- [Obsidian](https://obsidian.md/)

## Limites et pistes d’amélioration

La compréhension de l’Arabizi repose sur des règles simples et peut se tromper. Les notes sont sélectionnées par correspondance de mots. Une recherche sémantique et la voix sont des pistes d’amélioration. Le modèle s’exécute sur la machine qui héberge Ollama.

## Tests

```powershell
python -m unittest test_jarves.py
```

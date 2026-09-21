# Hermes Agent — installation et configuration

[Hermes Agent](https://github.com/NousResearch/hermes-agent) est l'agent IA open source de
Nous Research. Ce dossier contient une configuration prête à l'emploi.

## 1. Installer (Linux, macOS, WSL2)

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
source ~/.bashrc
hermes --version
```

Windows natif (PowerShell) :

```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

## 2. Configurer

Copier la configuration et le modèle de secrets :

```bash
cp hermes/config.yaml ~/.hermes/config.yaml
cp hermes/.env.example ~/.hermes/.env
```

Puis renseigner une clé d'API dans `~/.hermes/.env`. Le plus simple est une clé
[OpenRouter](https://openrouter.ai/keys), qui donne accès à tous les modèles.

Alternative sans clé : `hermes setup --portal` ouvre une connexion OAuth Nous Portal.

## 3. Lancer

```bash
hermes                 # conversation interactive
hermes chat -q "Bonjour"   # question unique
hermes doctor          # diagnostic
hermes model           # changer de fournisseur ou de modèle
hermes tools           # activer/désactiver des outils
hermes gateway         # passerelle Telegram, Discord, etc.
```

## Notes

- Les secrets vont dans `~/.hermes/.env`, les réglages dans `~/.hermes/config.yaml`.
- `hermes config set model.default <modèle>` modifie un réglage sans éditer le fichier.
- Le fichier `.env` rempli est ignoré par git via `hermes/.gitignore`.

# Projet IA - Voix à texte à texte à voix - Traduction ANG à FRA

Ce projet permet de transcrire un fichier audio contenant de la voix en anglais (Speech-to-Text), de traduire cette transcription en français (Text-to-Text), puis de synthétiser le texte traduit en voix française (Text-to-Speech).

## Modèles utilisés

Le projet s'appuie sur la bibliothèque `transformers` de Hugging Face et utilise les modèles pré-entraînés suivants :

1. **Speech-to-Text (Transcription)** :
   - **Modèle** : `openai/whisper-small`
   - **Rôle** : Reconnaître et transcrire la voix anglaise issue du fichier audio d'entrée.

2. **Traduction (Anglais vers Français)** :
   - **Modèle** : `google-t5/t5-small`
   - **Rôle** : Traduire le texte transcrit de l'anglais vers le français.

3. **Text-to-Speech (Synthèse vocale)** :
   - **Modèle** : `facebook/mms-tts-fra`
   - **Rôle** : Générer une voix de synthèse en français à partir du texte traduit.

---

## Utilisation du script

### 1. Prérequis et mise en place de l'environnement virtuel

Pour éviter les conflits de dépendances, il est fortement recommandé d'utiliser un environnement virtuel Python.

#### Sous Windows :
1. Ouvrez votre terminal (PowerShell ou Invite de commandes) dans le dossier du projet.
2. Créez l'environnement virtuel (si ce n'est pas déjà fait) :
   ```bash
   python -m venv .venv
   ```
3. Activez l'environnement virtuel :
   - **PowerShell** :
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   - **Invite de commandes (cmd)** :
     ```cmd
     .venv\Scripts\activate.bat
     ```

#### Sous macOS / Linux :
1. Créez l'environnement virtuel :
   ```bash
   python3 -m venv .venv
   ```
2. Activez l'environnement virtuel :
   ```bash
   source .venv/bin/activate
   ```

---

### 2. Installation des librairies

Une fois l'environnement virtuel activé, installez toutes les dépendances requises listées dans le fichier **requirements.txt** en exécutant :

```bash
pip install -r requirements.txt
```

> [NOTE]
> L'installation et le téléchargement des modèles Hugging Face s'effectueront automatiquement lors de la première exécution du script, ce qui peut prendre quelques instants selon votre connexion Internet.

---

### 3. Configuration et changement du fichier d'entrée

Par défaut, le script traite un fichier audio nommé `download.mp3` présent à la racine du projet.

Pour utiliser un autre fichier audio :
1. Placez votre fichier audio (au format `.mp3`, `.wav`, etc.) dans le répertoire du projet.
2. Ouvrez le fichier **main.py** et modifiez la variable `AUDIO_PATH` à la ligne 8 :
   ```python
   AUDIO_PATH = "votre_fichier.mp3"
   ```

---

### 4. Exécution du script

Lancez l'exécution du script avec la commande :

```bash
python main.py
```

Le script va :
1. Lire et convertir (en mono si nécessaire) le fichier audio d'entrée.
2. Réaliser la transcription textuelle en anglais.
3. Traduire le texte obtenu de l'anglais vers le français.
4. Générer le fichier audio final sous le nom `output.wav` à la racine du projet.

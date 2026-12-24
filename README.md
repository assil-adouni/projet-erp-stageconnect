# StageConnect — Plateforme intelligente de recrutement, stages et opportunités

Projet final *Gestion des Technologies de l'Information* — ISG Sousse (M. Wahbi Saied).
Plateforme web basée sur **Odoo 19 (Community)** couplée à des workflows IA **n8n**, le tout en local avec Docker.

## Fonctionnalités
- Publication des offres de stage et d'emploi sur le site Odoo, candidature avec dépôt de CV.
- **Workflow n8n n°1** : analyse IA du CV (extraction des compétences, score de compatibilité 0-100 avec l'offre) et mise à jour automatique de la fiche candidat dans Odoo.
- **Workflow n8n n°2** : chatbot IA sur le site (recherche d'offres, recommandations, suivi de candidature, création de piste CRM).
- **Module Odoo `stage_connect`** : entreprises partenaires, conventions de stage (cycle brouillon → terminée), tableau de matching IA, bouton « Analyser avec l'IA ».

## Architecture
| Service | Image | Port |
|---|---|---|
| Odoo | `odoo:19.0` | 8069 |
| PostgreSQL | `postgres:16` | interne |
| n8n | `n8nio/n8n` | 5678 |

```
projet-erp-stageconnect/
├── docker-compose.yml
├── config/odoo.conf
├── custom_addons/stage_connect/     # module Odoo personnalisé
├── workflows/                       # exports n8n (.json)
│   ├── cv-analysis.json
│   └── chatbot.json
└── docs/diagrams.md                 # Use Case + BPMN
```

## Lancer le projet
Prérequis : Docker Desktop, Git, VS Code.

```bash
git clone https://github.com/assil-adouni/projet-erp-stageconnect.git
cd projet-erp-stageconnect
docker compose up -d
docker ps        # db, odoo, n8n doivent être "Up"
```

### 1. Odoo — http://localhost:8069
1. Créer la base : Master Password `master_password_123`, base `db_projet`, e-mail `admin@projet.com`, mot de passe `admin`.
2. Installer les applications : **Recrutement, Site Web, CRM, Employés**.
3. Installer le module personnalisé :
```bash
docker compose exec odoo odoo -d db_projet -i stage_connect --stop-after-init
docker compose restart odoo
```
4. Créer des offres dans Recrutement et les publier sur le site.
5. (Mode développeur) *Paramètres → Technique → Paramètres système* : clé `stage_connect.n8n_cv_webhook`, valeur `http://n8n:5678/webhook/cv-analysis`.

### 2. n8n — http://localhost:5678
1. Créer le compte administrateur local.
2. Créer les credentials :
   - **Odoo API** : URL `http://odoo:8069`, base `db_projet`, utilisateur `admin@projet.com`, mot de passe `admin`.
   - **Google Gemini (PaLM) API** : clé gratuite sur https://aistudio.google.com/apikey.
3. Importer `workflows/cv-analysis.json` et `workflows/chatbot.json` (*⋮ → Import from file*), puis choisir les credentials dans les nœuds Odoo et Gemini.
4. Activer les deux workflows.

### 3. Intégration site web (chatbot)
Dans Odoo : *Site Web → Paramètres → Code personnalisé (Head and Body)* : ajouter le script `@n8n/chat` pointant vers l'URL du *Chat Trigger* du workflow (voir `docs/`).

### 4. Déclenchement automatique de l'analyse des CV
*Paramètres → Technique → Actions automatisées* : modèle **Candidature**, déclencheur **À la création**, action **Envoyer une notification webhook** vers `http://n8n:5678/webhook/cv-analysis`.

## Travail en équipe
Une branche par tâche (`feature/...`), Pull Request relue par le chef d'équipe avant fusion dans `main`.

## Équipe
Chef d'équipe : Assil Adouni — *(compléter la liste des membres)*

> Les identifiants ci-dessus sont ceux de l'environnement de développement local uniquement.

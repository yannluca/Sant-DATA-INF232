# MediData – TP INF 232 EC2
## Application de collecte de données médicales (Flask + Python)

---

## 📁 Structure du projet

```
tp_inf232/
├── app.py               ← Serveur Flask (API REST)
├── requirements.txt     ← Dépendances Python
├── vercel.json          ← Config déploiement Vercel
└── templates/
    └── index.html       ← Interface utilisateur
```

---

## ▶️ Lancer en local

```bash
# 1. Installer les dépendances
pip install -r requirements.txt

# 2. Lancer l'application
python app.py

# 3. Ouvrir dans le navigateur
http://localhost:5000
```

---

## 🚀 Déploiement sur Vercel (étape par étape)

### Étape 1 – Créer un compte GitHub
- Aller sur https://github.com et créer un compte
- Créer un nouveau repository : "medidata-inf232"
- Uploader tous les fichiers du projet

### Étape 2 – Créer un compte Vercel
- Aller sur https://vercel.com
- Cliquer "Sign Up" → choisir "Continue with GitHub"
- Autoriser Vercel à accéder à votre GitHub

### Étape 3 – Importer le projet
- Dans le dashboard Vercel, cliquer "Add New Project"
- Choisir votre repository "medidata-inf232"
- Vercel détecte automatiquement Python/Flask grâce à vercel.json
- Cliquer "Deploy"

### Étape 4 – Récupérer le lien
- Après ~2 minutes, Vercel donne un lien du type :
  https://medidata-inf232.vercel.app
- C'est ce lien que vous envoyez à votre professeur !

---

## ⚠️ Note importante sur le stockage Vercel
Vercel est "serverless" – les fichiers /tmp sont éphémères.
Pour une persistance réelle, intégrer une base de données gratuite :
- **Neon** (PostgreSQL gratuit) : https://neon.tech
- **Supabase** : https://supabase.com
- **MongoDB Atlas** : https://mongodb.com/atlas

---

## 📊 Données collectées (variables)
| Variable | Type | Utilisation ML |
|---|---|---|
| age | int | Feature régression/classification |
| poids, taille, imc | float | Feature régression |
| tension_sys, tension_dia | int | Feature classification |
| glycemie, cholesterol | float | Feature classification |
| diagnostic | string (label) | Target supervisé |
| sexe | catégorie | Feature encodable |

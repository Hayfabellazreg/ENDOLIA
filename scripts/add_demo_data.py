# scripts/add_demo_data.py
"""
Script pour ajouter des données de démonstration (Demo Data) :
1. Utilisateurs de test dans la base de données backend (Flask / SQLite)
2. Patients et rendez-vous de démonstration dans le frontend (AppContext)
"""
import sys
import json
import subprocess
from pathlib import Path

# Paths
ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "backend"
FRONTEND_DIR = ROOT_DIR / "frontend"
APP_CONTEXT_FILE = FRONTEND_DIR / "src" / "context" / "AppContext.jsx"
JS_SCRIPT = ROOT_DIR / "scripts" / "add_demo_data.js"

sys.path.insert(0, str(BACKEND_DIR))

def seed_backend_users():
    print("🔵 [1/2] Seeding backend database users...")
    try:
        from app import create_app, db
        from app.models import User

        app = create_app()
        with app.app_context():
            db.create_all()

            demo_users = [
                {"username": "admin", "email": "admin@endolia.com"},
                {"username": "dr_sarah_benali", "email": "doctor@endolia.com"},
                {"username": "nadia_khalil", "email": "secretaire@endolia.com"},
                {"username": "demo_doctor", "email": "demo@endolia.com"},
            ]

            added = 0
            for u_data in demo_users:
                existing = User.query.filter_by(email=u_data["email"]).first()
                if not existing:
                    user = User(username=u_data["username"], email=u_data["email"])
                    db.session.add(user)
                    added += 1
                    print(f"   ➕ Ajouté: {u_data['username']} ({u_data['email']})")
                else:
                    print(f"   ℹ️ Existe déjà: {existing.username} ({existing.email})")

            if added > 0:
                db.session.commit()
                print(f"✅ {added} utilisateur(s) démo enregistré(s) dans la base backend.")
            else:
                print("✅ Tous les utilisateurs démo sont déjà présents dans la base.")
    except Exception as e:
        print(f"⚠️ Erreur lors du seed backend: {e}")

def seed_frontend_data():
    print("\n🟣 [2/2] Seeding frontend demo patients & appointments...")
    try:
        if JS_SCRIPT.exists():
            res = subprocess.run(["node", str(JS_SCRIPT)], capture_output=True, text=True, check=True)
            print(f"   {res.stdout.strip()}")
            print("✅ Données démo frontend insérées avec succès.")
        else:
            print(f"⚠️ Script {JS_SCRIPT} introuvable.")
    except Exception as e:
        print(f"⚠️ Erreur lors de l'exécution de add_demo_data.js: {e}")

if __name__ == "__main__":
    print("==================================================")
    print("      ENDOLIA — Génération des données démo      ")
    print("==================================================")
    seed_backend_users()
    seed_frontend_data()
    print("\n🎉 Terminé ! Les données de démonstration sont prêtes.")

import json
import os
import firebase_admin
from firebase_admin import credentials, firestore

def migrate_to_firestore():
    # Authenticate using Application Default Credentials, never a committed key.
    if not firebase_admin._apps:
        firebase_admin.initialize_app(
            credentials.ApplicationDefault(),
            {"projectId": "scanflowai-28230"},
        )

    db = firestore.client()

    # 2. Read local db.json
    local_db_path = "local_storage/db.json"
    if not os.path.exists(local_db_path):
        print("Local db.json not found.")
        return

    with open(local_db_path, "r") as f:
        data = json.load(f)

    # 3. Migrate Users
    print("Migrating users...")
    for user in data.get("users", []):
        db.collection("users").document(user["id"]).set(user)

    # 4. Migrate Hospitals
    print("Migrating hospitals...")
    for hosp in data.get("hospitals", []):
        db.collection("hospitals").document(hosp["id"]).set(hosp)

    # 5. Migrate Doctors
    print("Migrating doctors...")
    for doc in data.get("doctors", []):
        db.collection("doctors").document(doc["id"]).set(doc)

    # 6. Migrate Cases
    print("Migrating cases...")
    for case in data.get("cases", []):
        db.collection("cases").document(case["case_id"]).set(case)

    print("Migration complete!")

if __name__ == "__main__":
    migrate_to_firestore()

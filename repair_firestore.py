import firebase_admin
from firebase_admin import credentials, firestore

def repair_roles():
    # Authenticate using Application Default Credentials, never a committed key.
    if not firebase_admin._apps:
        firebase_admin.initialize_app(
            credentials.ApplicationDefault(),
            {"projectId": "scanflowai-28230"},
        )

    db = firestore.client()

    # 1. Update Users (Radiologists)
    users = db.collection("users").get()
    for doc in users:
        u = doc.to_dict()
        if "role" not in u:
            print(f"Updating user {u.get('email')} -> role: radiologist")
            db.collection("users").document(doc.id).update({"role": "radiologist"})

    # 2. Update Hospitals
    hosps = db.collection("hospitals").get()
    for doc in hosps:
        h = doc.to_dict()
        if "role" not in h:
            print(f"Updating hospital {h.get('email')} -> role: admin")
            db.collection("hospitals").document(doc.id).update({"role": "admin"})

    print("Role repair complete.")

if __name__ == "__main__":
    repair_roles()

import firebase_admin
from firebase_admin import credentials, auth
import json
import os
import streamlit as st

# Helper to get secrets (works with both st.secrets and os.environ)
def get_secret(key, default=None):
    try:
        return st.secrets[key]
    except:
        from dotenv import load_dotenv
        load_dotenv()
        return os.getenv(key, default)

service_json = get_secret("FIREBASE_SERVICE_ACCOUNT_JSON")
if not service_json:
    raise RuntimeError("FIREBASE_SERVICE_ACCOUNT_JSON not set in environment or secrets")

service_dict = json.loads(service_json) if isinstance(service_json, str) else service_json

# Fix escaped newlines in private_key if present
if "private_key" in service_dict and isinstance(service_dict["private_key"], str):
    service_dict["private_key"] = service_dict["private_key"].replace("\\n", "\n")

cred = credentials.Certificate(service_dict)

if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

def verify_token(id_token: str):
    try:
        decoded = auth.verify_id_token(id_token)
        return decoded  # uid, email, etc.
    except Exception as e:
        print("Token error:", e)
        return None

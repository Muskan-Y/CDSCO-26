import hashlib
from app.utils.token_vault import store_token

def pseudonymise(value: str, salt="CDSCO_SECURE_SALT"):
    token = hashlib.sha256((value + salt).encode()).hexdigest()
    token_id = f"TOKEN_{token[:12]}"
    store_token(token_id, value)
    return token_id
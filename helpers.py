import uuid

def generate_unique_email():
    return f"user_{uuid.uuid4().hex[:8]}@example.com"

def generate_unique_ad_name():
    return f"Объявление_{uuid.uuid4().hex[:8]}"


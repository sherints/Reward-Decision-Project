PERSONAS = {
    "u1": "NEW",
    "u2": "RETURNING",
    "u3": "POWER"
}

def get_persona(user_id: str):
    return PERSONAS.get(user_id, "RETURNING")
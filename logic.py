# logic.py
from knowledge_base import KB

def get_response(user_input):
    text = user_input.lower()

    for intent in KB:
        for keyword in KB[intent]["keywords"]:
            if keyword in text:
                return KB[intent]["response"]

    return KB["default"]["response"]

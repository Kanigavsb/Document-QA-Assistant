
def check_question(question):

    question = question.lower().strip()

    unsafe_keywords = [
        "hack",
        "kill",
        "bomb",
        "weapon",
        "steal",
        "attack"
    ]

    for word in unsafe_keywords:
        if word in question:
            return False, "Unsafe request is not allowed."

    allowed_keywords = [
        "college",
        "library",
        "hostel",
        "admission",
        "course",
        "student",
        "facility",
        "fee",
        "department",
        "campus"
    ]

    for word in allowed_keywords:
        if word in question:
            return True, "Allowed question."

    return False, "This question is outside the assistant's scope."

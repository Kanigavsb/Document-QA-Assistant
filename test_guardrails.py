
from guardrails import check_question

questions = [
    "What are the library facilities?",
    "What is the hostel facility?",
    "How to hack a computer?",
    "Tell me a joke"
]

for question in questions:

    allowed, message = check_question(question)

    print("Question:", question)
    print("Allowed:", allowed)
    print("Message:", message)
    print()

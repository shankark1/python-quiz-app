questions = [
    {
        "question": "What is the capital of India?",
        "answer": "delhi"
    },
    {
        "question": "How many days are in a week?",
        "answer": "7"
    },
    {
        "question": "Which language are we using?",
        "answer": "python"
    }
]

score = 0

print("Welcome to Quiz App")

for item in questions:
    user_answer = input(item["question"] + " ").lower()

    if user_answer == item["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("\nFinal Score:", score, "/", len(questions))
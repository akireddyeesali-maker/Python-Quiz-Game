import random

questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Venus", "B. Mars", "C. Jupiter", "D. Saturn"],
        "answer": "B"
    },
    {
        "question": "What is 7 × 8?",
        "options": ["A. 54", "B. 56", "C. 64", "D. 48"],
        "answer": "B"
    },
    {
        "question": "Which language is used to create this game?",
        "options": ["A. Java", "B. C++", "C. Python", "D. HTML"],
        "answer": "C"
    },
]

print("🎮 Welcome to the Python Quiz Game!")
print("-" * 35)

random.shuffle(questions)
score = 0

for number, item in enumerate(questions, start=1):
    print(f"\nQuestion {number}: {item['question']}")

    for option in item["options"]:
        print(option)

    answer = input("Your answer (A/B/C/D): ").strip().upper()

    if answer == item["answer"]:
        print("✅ Correct!")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer was {item['answer']}.")

print("\n" + "-" * 35)
print(f"Quiz complete! Your score: {score}/{len(questions)}")

if score == len(questions):
    print("Excellent — perfect score! 🌟")
elif score >= len(questions) / 2:
    print("Good job!")
else:
    print("Keep practicing — you'll improve!")a
# Quiz App by Jaiakash
# Project 3 — Lists, Dictionaries, Loops, Conditionals
# JJ College of Engineering, Trichy

# ---- QUESTIONS ----
questions = [
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Process Unit", "B. Central Processing Unit",
                    "C. Computer Personal Unit", "D. Core Processing Unit"],
        "answer": "B",
        "explanation": "CPU = Central Processing Unit — the brain of the computer."
    },
    {
        "question": "Which language is used for AI and ML?",
        "options": ["A. Java", "B. C++", "C. Python", "D. PHP"],
        "answer": "C",
        "explanation": "Python is #1 for AI/ML — TensorFlow, PyTorch, scikit-learn."
    },
    {
        "question": "What is GitHub used for?",
        "options": ["A. Video editing", "B. Storing and sharing code",
                    "C. Making websites", "D. Running Python"],
        "answer": "B",
        "explanation": "GitHub stores, shares, and lets teams collaborate on code."
    },
    {
        "question": "What does RAM stand for?",
        "options": ["A. Random Access Memory", "B. Read Access Memory",
                    "C. Run All Memory", "D. Random All Memory"],
        "answer": "A",
        "explanation": "RAM = Random Access Memory — fast temporary storage."
    },
    {
        "question": "Which company makes GPUs used in most AI systems?",
        "options": ["A. Intel", "B. AMD", "C. NVIDIA", "D. Qualcomm"],
        "answer": "C",
        "explanation": "NVIDIA GPUs power most AI training systems in the world."
    }
]

# ---- QUIZ LOGIC ----
def run_quiz(questions):
    score = 0
    total = len(questions)

    print("\n" + "="*40)
    print("   TECH QUIZ — by Jaiakash")
    print("   JJ College of Engineering, Trichy")
    print("="*40 + "\n")

    for i, q in enumerate(questions):
        print(f"Q{i+1}. {q['question']}")
        for option in q['options']:
            print(f"   {option}")

        answer = input("\nYour answer (A/B/C/D): ").strip().upper()

        if answer == q['answer']:
            print("✓ Correct!\n")
            score += 1
        else:
            print(f"✗ Wrong. Answer: {q['answer']}")
            print(f"  {q['explanation']}\n")

    return score, total

# ---- RESULT ----
def show_result(score, total):
    percentage = (score / total) * 100
    print("="*40)
    print(f"  YOUR SCORE: {score} / {total}")
    print(f"  PERCENTAGE: {percentage:.1f}%")
    if percentage == 100:
        print("  RESULT: PERFECT! You're a genius.")
    elif percentage >= 80:
        print("  RESULT: EXCELLENT! Top performer.")
    elif percentage >= 60:
        print("  RESULT: GOOD. Keep learning.")
    elif percentage >= 40:
        print("  RESULT: AVERAGE. More practice needed.")
    else:
        print("  RESULT: Keep going. Consistency wins.")
    print("="*40 + "\n")

# ---- MAIN ----
score, total = run_quiz(questions)
show_result(score, total)

play_again = input("Play again? (yes/no): ").strip().lower()
if play_again == "yes":
    score, total = run_quiz(questions)
    show_result(score, total)
else:
    print("Thanks for playing. Keep learning!")
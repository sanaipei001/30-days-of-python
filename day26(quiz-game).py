# Day 24 - Quiz game
questions = [
    ("Capital of France?", "paris"),
    ("5 + 7 = ?", "12")
]
score = 0
for q,a in questions:
    resp = input(q + " ").strip().lower()
    if resp == a:
        score += 1
print(f"Score: {score}/{len(questions)}")
print("Quiz complete!")
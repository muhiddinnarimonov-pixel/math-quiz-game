import random

def math_quiz():
    print("Welcome to the Math Quiz Game!")
    score = 0
    
    for i in range(5):
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        operation = random.choice(['+', '-', '*'])
        
        if operation == '+':
            correct_answer = num1 + num2
            op_symbol = '+'
        elif operation == '-':
            correct_answer = num1 - num2
            op_symbol = '-'
        else:
            correct_answer = num1 * num2
            op_symbol = '×'
            
        question = f"Question {i+1}: {num1} {op_symbol} {num2} = "
        try:
            user_answer = int(input(question))
        except ValueError:
            print("Please enter a valid number next time! (0 points for this question)")
            continue
            
        if user_answer == correct_answer:
            print("Correct! 🎉")
            score += 1
        else:
            print(f"Wrong! ❌ The correct answer was {correct_answer}")
            
    print("-" * 20)
    print(f"Game Over! Your final score is {score} out of 5.")
    if score == 5:
        print("Excellent job! Perfect score! 🏆")

math_quiz()

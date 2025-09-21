import requests
import random
import HTML


EDUCATION_CATEGORY_ID=9 
API_URL = "https://opentdb.com/api.php?amount=10&category={EDUCTION_CATEGORY}&type=multiple"
def get_education_questions():
    response = requests.get(API_URL)
    if response.status_code == 200:
     data = response.json()
     if data['response_code'] == 0 and data['results']:
         return data['results']
    return None
def run_quiz():
    questions = get_education_questions()
    if not questions:
        print("Failed to retrieve questions. Please try again later.")
        return

    score = 0
    print(welcome to the Education Quiz!")
        print(f"Q{idx + 1}: {HTML.unescape(question['question'])}")
        options = question['incorrect_answers'] + [question['correct_answer']]
        random.shuffle(options)

        for i, option in enumerate(options):
            print(f"{i + 1}. {HTML.unescape(option)}")

        answer = input("Your answer (1-4): ")
        if options[int(answer) - 1] == question['correct_answer']:
            print("Correct!\n")
            score += 1
    
        else:
            print(f"Wrong! The correct answer was: {HTML.unescape(question['correct_answer'])}\n")

    print(f"Quiz completed! Your final score is {score} out of {len(questions)}.") 
    for idx, question in enumerate(questions):
        print("Welcome to the Education Quiz!")
    for idx, question in enumerate(questions):
        print(f"Q{idx + 1}: {HTML.unescape(question['question'])}")
        options = question['incorrect_answers'] + [question['correct_answer']]
        random.shuffle(options)

        for i, option in enumerate(options):
            print(f"{i + 1}. {HTML.unescape(option)}")

        answer = input("Your answer (1-4): ")
        if options[int(answer) - 1] == question['correct_answer']:
            print("Correct!\n")
            score += 1
    
        else:
            print(f"Wrong! The correct answer was: {HTML.unescape(question['correct_answer'])}\n")
            while True:
                try:
                    answer = int(input("Your answer (1-4): "))
                    if 1 <= answer <= 4:
                        break
                    else:
                        print("Please enter a number between 1 and 4.")
                except ValueError:
                    print("Invalid input. Please enter a number between 1 and 4.")
    print(f"Quiz completed! Your final score is {score} out of {len(questions)}.")
    print(f"Quiz completed! Your final score is {score} out of {len(questions)}.")
    print(f"Quiz completed! Your final score is {score} out of {len(questions)}.")
    print(f"Quiz completed! Your final score is {score} out of {len(questions)}.")"")
    for idx, question in enumerate(questions):
        print("Welcome to the Education Quiz!")
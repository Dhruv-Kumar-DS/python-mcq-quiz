def run_quiz():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A) Paris", "B) London", "C) Rome", "D) Berlin"],
            "answer": "A) Paris"
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["A) Earth", "B) Jupiter", "C) Mars", "D) Saturn"],
            "answer": "B) Jupiter"
        },
        {
            "question": "Who wrote 'To Kill a Mockingbird'?",
            "options": ["A) Harper Lee", "B) J.K. Rowling", "C) Ernest Hemingway", "D) Mark Twain"],
            "answer": "A) Harper Lee"
        },
        {
            "question": "What is the chemical symbol for water?",
            "options": ["A) H2O", "B) CO2", "C) O2", "D) NaCl"],
            "answer": "A) H2O"
        },
        {
            "question": "Who painted the Mona Lisa?",
            "options": ["A) Vincent van Gogh", "B) Pablo Picasso", "C) Leonardo da Vinci", "D) Michelangelo"],
            "answer": "C) Leonardo da Vinci"
        },
        {
            "question": "What is the largest mammal?",
            "options": ["A) Elephant", "B) Blue Whale", "C) Giraffe", "D) Hippopotamus"],
            "answer": "B) Blue Whale"
        },
        {
            "question": "What is the smallest prime number?",
            "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
            "answer": "C) 2"
        },
        {
            "question": "Who is known as the 'Father of Computers'?",
            "options": ["A) Alan Turing", "B) Charles Babbage", "C) Bill Gates", "D) Steve Jobs"],
            "answer": "B) Charles Babbage"
        },
        {
            "question": "What is the chemical symbol for gold?",
            "options": ["A) Au", "B) Ag", "C) Fe", "D) Hg"],
            "answer": "A) Au"
        },
        {
            "question": "Who wrote 'Pride and Prejudice'?",
            "options": ["A) Jane Austen", "B) Emily Brontë", "C) Charles Dickens", "D) William Shakespeare"],
            "answer": "A) Jane Austen"
        }
    ]
    score = 0
    '''
    ENUMERATE FUNCTION: is used to get index and value from a list. 
    example: for index, value in enumerate(list):(['a', 'b', 'c']): 
    print(index, value) will output: 0 a, 1 b, 2 c 
    '''
    for index, q in enumerate(questions):
        #print(index, q)
        print(f"Question {index + 1}: {q['question']}")
        for option in q['options']:
            print(option)
        user_answer = input("Your answer : (A, B, C, or D) ") 
        if user_answer.strip().upper() == q['answer'][0]:  # Compare the first character of the answer
            print("Correct!\n")
            score += 1

    print(f"Your final score is: {score} out of {len(questions)}")

run_quiz()
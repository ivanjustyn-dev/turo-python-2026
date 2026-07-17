# Examination program
# the exam is multiple choice
# each question should have 4 choices
# only one of the choices is correct


# give atleast 5 questions with 4 choices each (1 correct 3 wrong)
# after each run, the program should show how many the users got correct over wrong
# example, the user got 3 answers correct and 2 wrong, so it should show 3/5


# What is Ivan's pet?
# a. Bird
# b. Cat
# c. Dog - correct
# d. Mouse

# What is the center of the solar system?
# a. Sun - correct
# b. Moon
# c. Earth
# d. your mom

# What is the capital of the Philippines?
# a. Mumbai
# b. Manila - correct
# c. USA
# d. sa puso mo

# What is the name of our galaxy?
# a. Milky way - correct
# b. Andromeda
# c. oo
# d. sya

# What programming language are we using in this session?
# a. Python - correct
# b. Java
# c. Javascript
# d. c#

questions = [
    {
        "question": "What is Ivan's pet?",
        "a": "Bird",
        "b": "Cat",
        "c": "Dog",
        "d": "Mouse",
        "correct": "c"
    },
    {
        "question": "What is the center of the solar system?",
        "a": "Sun",
        "b": "Moon",
        "c": "Earth",
        "d": "Your mom",
        "correct": "a"
    },
    {
        "question": "What is the capital of the Philippines?",
        "a": "Mumbai",
        "b": "Manila",
        "c": "USA",
        "d": "sa puso mo",
        "correct": "b"
    },
    {
        "question": "What is the name of our galaxy?",
        "a": "Milky way",
        "b": "Andromeda",
        "c": "oo",
        "d": "sya",
        "correct": "a"
    },
    {
        "question": "What programming language are we using in this session?",
        "a": "Python",
        "b": "Java",
        "c": "Javascript",
        "d": "c#",
        "correct": "a"
    }
]

retry_answer = "yes"
while retry_answer.lower() == "yes" or retry_answer.lower() == "y":
    score = 0
    for question in questions:
        print("Question: " + question["question"])
        print("a. " + question["a"])
        print("b. " + question["b"])
        print("c." + question["c"])
        print("d." + question["d"])

        answer = input("Answer: ")
        if answer == question["correct"]:
            score = score + 1

    print("Score: "+ str(score) + "/" + str(len(questions)))
    retry_answer = input("Retake exam? ")

print("End of exam")
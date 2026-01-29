# kon banega crorepatii (KBC) game
questions = [
    [
        "What is the capital of France?", 
        "Berlin", "Madrid", "Paris", "Rome", 3
    ],
    [
        "Which planet is known as the Red Planet?", 
        "Earth", "Mars", "Jupiter", "Saturn", 2
    ],
    [
        "Who developed the Python programming language?", 
        "Guido van Rossum", "Elon Musk", "Bill Gates", "Mark Zuckerberg", 1
    ],
    [
        "Which element has the chemical symbol 'O'?", 
        "Gold", "Silver", "Oxygen", "Iron", 3
    ],
    [
        "Which is the largest ocean on Earth?", 
        "Atlantic", "Indian", "Arctic", "Pacific", 4
    ],
    [
        "In which year did India get independence?", 
        "1942", "1947", "1950", "1935", 2
    ],
    
    [
        "Which of these is not a programming language?", 
        "Java", "HTML", "C++", "Python", 2
    ],
    [
        "What does 'CPU' stand for?", 
        "Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Central Processor Unifier", 2
    ],
    [
        "Which animal is known as the 'Ship of the Desert'?", 
        "Horse", "Elephant", "Camel", "Donkey", 3
    ],
    [
        "How many continents are there in the world?", 
        "5", "6", "7", "8", 3
    ],
    [
        "Which is the smallest country in the world?", 
        "Vatican City", "Monaco", "Maldives", "Malta", 1
    ],
    [
        "What is the square root of 144?", 
        "10", "11", "12", "14", 3
    ],
    [
        "Which gas do plants absorb from the atmosphere?", 
        "Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen", 2
    ],
    [
        "Who wrote the play 'Romeo and Juliet'?", 
        "Charles Dickens", "William Shakespeare", "Mark Twain", "Leo Tolstoy", 2
    ],
    [
        "Which is the longest river in the world?", 
        "Amazon", "Ganga", "Nile", "Mississippi", 3
    ],
    [
        "What is the brain of a computer system?", 
        "RAM", "Hard Disk", "CPU", "Monitor", 3
    ]
]
prize_money = [1000, 2000, 3000, 5000, 10000,20000, 40000, 80000, 160000, 320000, 640000, 1250000, 2500000, 5000000, 10000000, 70000000]
print("Welcome to KBC!")
total_prize = 0
for i in range(0, len(questions)):
    question=questions[i]
    print(f"question :{question[0]}")
    print(f"question for Rs.{prize_money[i]}:")
    print(f"a. {question[1]}             b. {question[2]}  ")
    print(f"c. {question[3]}             d. {question[4]}  ")
    try:
     reply=int(input("enter your option (1-4):"))
    except ValueError:
        print("Error: opertion is out of range")
    if (reply==question[-1]):
      total_prize+=prize_money[i]
      print(f"congratulations! you have won Rs.{total_prize}")
      if(i==4):
        print("you have reached the 1st milestone and secured Rs.10000")
      elif(i==9):
        print("you have reached the 2nd milestone and secured Rs.320000")
    else:
        print("sorry , your answer is wrong.")
        break
print(f"you have won a total prize money of Rs.{total_prize}")
playing = input("Do you want to play?")
if playing != "yes":
    quit()

print("Welcome to my computer quiz")
answer = 0
question = input("What does CPU stands for?")
if question == "central processing unit":
    print("The answer is correct")
    answer = answer + 1
else:
    print("The answer is incorrect")

question = input("What does GPU stands for?")
if question == "graphics processing unit":
    print("The answer is correct")
    answer = answer + 1
else:
    print("The answer is incorrect")

question = input("What does RAM stands for?")
if question == "random access memory":
    print("The answer is correct")
    answer = answer + 1
else:
    print("The answer is incorrect")

question = input("What does AI&ML stands for?")
if question == "Artificial Intelligence And Machine Learning":
    print("The answer is correct")
    answer = answer + 1
else:
    print("The answer is incorrect")

question = input("What does ROM stands for?")
if question == "read only memory":
    print("The answer is correct")
    answer = answer + 1
else:
    print("The answer is incorrect")

print(f"you got {answer} out of 5 mark")

if answer == 5:
    print("the player is excellent, well played")
elif answer == 4:
    print("very good, well played")
elif answer == 3:
    print("good, not bad")
elif answer == 2:
    print("Needs to be improved")
elif answer == 1:
    print("Try Hard for the next time")
else:
    print("No correct answers keep practising")

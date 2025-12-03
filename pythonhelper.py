import random

irregularNumbers = {}
correctQuestionCount = 0

def openSpecificList(filename):
    dictionary = {}
    with open(filename) as NumberFile:
        for line in NumberFile:
            (key, val) = line.split()
            dictionary[key] = val
        NumberFile.close()
    return dictionary

if __name__ == "__main__":
    try:
        irregularNumbers = openSpecificList("textfiles/irregular_small.txt")
        totalNumbers = input("How many numbers do you want to be tested on?\n")
        for i in range(int(totalNumbers)):
            quiznumber = random.randint(0, 20)
            print(f"Your random number is {quiznumber}! How do you spell this?")
            result = input()
            if result.lower() == irregularNumbers[str(quiznumber)]:
                correctQuestionCount+=1
        print(f"Your final quiz result is {correctQuestionCount}/{totalNumbers}")
    except Exception as e:
        print(f"Error: {e}")

""" 
Upgrade compatibility up to 100 is the next objective
Mistake memorizer side objective
"""
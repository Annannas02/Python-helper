import random

base_numbers = {
    0: "zero",
    1: "uno",
    2: "due",
    3: "tre",
    4: "quattro",
    5: "cinque",
    6: "sei",
    7: "sette",
    8: "otto",
    9: "nove",
    10: "dieci",
    11: "undici",
    12: "dodici",
    13: "tredici",
    14: "quattordici",
    15: "quindici",
    16: "sedici",
    17: "diciassette",
    18: "diciotto",
    19: "diciannove"
}

tens_words = {
    20: "venti",
    30: "trenta",
    40: "quaranta",
    50: "cinquanta",
    60: "sessanta",
    70: "settanta",
    80: "ottanta",
    90: "novanta"
}

def number_to_italian(n):
    # 0–19
    if n < 20:
        return base_numbers[n]

    # 20–99
    if n < 100:
        tens = (n // 10) * 10
        ones = n % 10

        word = tens_words[tens]

        if ones in (1, 8):
            word = word[:-1]  

        if ones != 0:
            return word + base_numbers[ones]
        return word

    # 100–999
    hundreds = n // 100
    last_two = n % 100

    # hundreds base
    if hundreds == 1:
        hundred_word = "cento"
    else:
        hundred_word = base_numbers[hundreds] + "cento"

    # cento → cent before 8x
    if 80 <= last_two < 90:
        hundred_word = hundred_word[:-1] 

    if last_two == 0:
        return hundred_word
    return hundred_word + number_to_italian(last_two)


if __name__ == "__main__":
    correct = 0
    try:
        total = int(input("How many numbers do you want to be tested on?\n"))

        for i in range(total):
            quiznumber = random.randint(0, 999)
            print(f"Your random number is {quiznumber}! How do you spell this?")
            answer = input().strip().lower()

            correct_spelling = number_to_italian(quiznumber)

            if answer == correct_spelling:
                print("Correct!")
                correct += 1
            else:
                print(f"Wrong! Correct answer: {correct_spelling}")

        print(f"\nYour final quiz result: {correct}/{total}")
        input("Press any key")

    except Exception as e:
        print(f"Error: {e}")

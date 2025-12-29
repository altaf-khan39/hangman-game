import random

term = ["apple", "banana", "pineapple", "strawberry", "mango", "guava", "peach", "kiwi", "grapes", "orange", "pistachio"]

arbitrary = random.choice(term)
extend = len(arbitrary)
void = "_" * extend
entity = 5
reckon = ""

print("***WELCOME TO HANGMAN***")

while entity > 0:
    print("\nthe word: ", void)
    print("lives: ", entity)
    print("guessed letters: ",", ".join(reckon))
    fathom = input("guess a letter: ").lower()

    if len(fathom) != 1:
        print("enter one word only")
        continue

    if not ("a" <= fathom <= "z"):
        print("please do not enter: numbers or symbols")
        continue

    if fathom in reckon:
        print("already guessed")
        continue

    reckon += fathom

    if fathom in arbitrary:
        print("correct")
        new_void = ""
        for i in range(extend):
            if arbitrary[i] == fathom:
                new_void += fathom
            else:
                new_void += void[i]

        void = new_void

    else:
        print("wrong")
        entity -= 1

    if "_" not in void:
        print("you won, the word was: ", arbitrary)
        break

if entity == 0:
    print("you lose, the word is", arbitrary)

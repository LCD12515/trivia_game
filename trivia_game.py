"""
Filename: trivia_game.py
Author: <Cintra-DeVantier, Leo>
Created: <09/11/2025>
Instructor: Holtslander
"""
import time
print("Hello user! Welcome to the trivia game programmed by yours truly. Do not use punctuation in your answers. Correct answers will increase your score, incorrect ones will do the opposite. At the end of the trivia, you will be shown your final score. Good Luck!\n")
time.sleep(9)
correctAnswers, score = 0, 0
questionsAndAnswers = [
    ["Does California border the Pacific, or Atlantic Ocean? (Just type either Pacific, or Atlantic)", "Pacific"],
    ["How many cities does Japan have? (Type in the integer)", "792"],
    ["How many NATO members are there as of 2024? (Type in the integer)", "32"],
    ["What is the 5th country in the acronym: BRICS?", "South Africa"],
    ["What country in Africa has the strongest military?", "Egypt"],
    ["What is the acronym for the Serbian Special Anti-Terrorist Unit? (In Serbian)", "CAJ"],
    ["Which country in Scandinavia was invaded by Germany during WW2? Norway, Sweden, or Finland?", "Norway"],
    ["In the aftermath of WW1, in order to prevent Germany from attacking again, the allies wrote the Treaty of ____?", "Versailles"],
    ["At the time of WW2, the Prime Minister of the United Kingdom was?", "Neville Chamberlain"],
    ["At the time of WW2, the Japanese Empire created suicide bomber planes called?", "Kamikaze"]
]

numeric = 0

while numeric < len(questionsAndAnswers):
    userInput = input(f"{questionsAndAnswers[numeric][0]}\n")
    if userInput.lower().replace(" ", "") == questionsAndAnswers[numeric][1].lower().replace(" ", ""):
        correctAnswers += 1
        score += 2
        print(f"Correct! Your score is now {score}.\n")
        time.sleep(2)
        numeric += 1
    else:
        score -= 1
        if score < 0:
            score = 0
        print(f"Incorrect. The correct answer was {questionsAndAnswers[numeric][1]}.\n")
        time.sleep(2)
        numeric += 1

print(f"Your final score comes up to {score} points. You got {correctAnswers}/10 questions right. Thanks for playing!")

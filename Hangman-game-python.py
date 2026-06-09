import random
words=["orange","mango","guva","grapes"]
word=random.choice(words)
guessed=[]
lives=6
while True:
    display=""
    for letter in word:
        if letter in guessed:
            display+=letter
        else:
            display+= "_"
    print("\nWord: ",display)
    print("Lives:",lives)
    if display==word:
        print("You Win!")
        break
    guess=input("Enter a letter:").lower()
    if guess in guessed:
        print("Already guessed!")
        continue
    guessed.append(guess)
    if guess in word:
        print("Correct")
    else:
        print("Wrong")
        lives-=1
    if lives==0:
        print("Game over!")
        print("The word was :",word)
        break
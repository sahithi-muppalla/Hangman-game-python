# 🎮 Hangman Game in Python

A simple command-line Hangman game built using Python.

This project was created as part of my Python learning journey. The game randomly selects a word, and the player must guess the word one letter at a time before running out of lives.

---

## 📌 Features

✅ Random word selection using the `random` module

✅ Hidden word display using underscores

✅ Letter-by-letter guessing

✅ Lives system

✅ Win condition

✅ Game Over condition

✅ Duplicate guess detection

✅ User-friendly console output

---

## 🛠 Technologies Used

- Python 3
- Random Module

---

## 📚 Python Concepts Practiced

This project helped me practice:

- Variables
- Lists
- Strings
- Loops (`while`, `for`)
- Conditional Statements (`if`, `elif`, `else`)
- User Input
- List Operations (`append`)
- Random Module
- Debugging

---

## 🎯 How the Game Works

1. The computer randomly selects a word.
2. The player guesses one letter at a time.
3. Correct letters are revealed in the word.
4. Incorrect guesses reduce the player's lives.
5. The game continues until:
   - The player guesses the entire word, or
   - The player loses all lives.

---

## ▶ Example Gameplay

```text
Word: _ _ _ _ _
Lives: 6

Enter a letter: a
✅ Correct!

Word: _ a _ a _
Lives: 6

Enter a letter: z
❌ Wrong!
Lives: 5
```

---

## 📂 Project Structure

```text
Hangman-Game/
│
├── hangman.py
└── README.md
```

---

## 🚀 Future Improvements

Some features I plan to add in future versions:

- Categories (Fruits, Animals, Countries)
- Difficulty Levels
- Score Tracking
- ASCII Hangman Drawing
- Play Again Option
- Guess Full Word Feature
- Hint System

---

## 💡 Challenges Faced

While building this project, I encountered several bugs and learned how to debug them, including:

- Managing guessed letters
- Updating the display correctly
- Handling duplicate guesses
- Implementing win/lose conditions
- Fixing issues caused by extra spaces in strings

These challenges helped me improve my problem-solving and debugging skills.

---

## 🏆 Learning Outcome

This project strengthened my understanding of:

- Python fundamentals
- Logic building
- Program flow
- Debugging techniques
- Writing interactive console applications

---

## 👩‍💻 Author

Built by a B.Tech AIML student as part of a Python learning journey.

---

⭐ If you like this project, feel free to star the repository.

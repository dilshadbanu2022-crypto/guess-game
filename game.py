import tkinter as tk
import random
from tkinter import messagebox
from playsound import playsound
# ---------------- WINDOW ----------------
window = tk.Tk()
window.title("🎮 Super Fun Guess Game")
window.geometry("500x500")
window.configure(bg="skyblue")

# ---------------- VARIABLES ----------------
level_max = 50
secret_number = random.randint(1, level_max)
score = 100

# ---------------- FUNCTIONS ----------------
def set_easy():
    global level_max, secret_number
    level_max = 50
    secret_number = random.randint(1, level_max)
    result_label.config(text="😄 Easy Mode Selected!")

def set_hard():
    global level_max, secret_number
    level_max = 200
    secret_number = random.randint(1, level_max)
    result_label.config(text="😈 Hard Mode Selected!")

def check_guess():
    global score, secret_number

    try:
        guess = int(entry.get())

        if guess < secret_number:
            score -= 5
            result_label.config(text="📉 Too low!")

        elif guess > secret_number:
            score -= 5
            result_label.config(text="📈 Too high!")

        else:
            result_label.config(text=f"🎉 YOU WIN! Score: {score}")
            messagebox.showinfo("Winner", "You guessed it right! 🎉")
            playsound("win.mp3")

    except:
        result_label.config(text="⚠️ Enter a number!")

    score_label.config(text=f"⭐ Score: {score}")

def restart_game():
    global secret_number, score
    secret_number = random.randint(1, level_max)
    score = 100
    entry.delete(0, tk.END)
    result_label.config(text="🔄 Game Restarted!")

# ---------------- UI ----------------
title = tk.Label(window, text="🎯 Guess The Number", font=("Arial", 20, "bold"), bg="skyblue")
title.pack(pady=10)

score_label = tk.Label(window, text="⭐ Score: 100", font=("Arial", 16), bg="skyblue")
score_label.pack()

entry = tk.Entry(window, font=("Arial", 18), justify="center")
entry.pack(pady=10)

tk.Button(window, text="🎮 Guess", font=("Arial", 14), command=check_guess).pack(pady=5)

tk.Button(window, text="😄 Easy", command=set_easy).pack(side="left", padx=20, pady=10)
tk.Button(window, text="😈 Hard", command=set_hard).pack(side="right", padx=20, pady=10)

tk.Button(window, text="🔄 Restart", command=restart_game).pack(pady=10)

result_label = tk.Label(window, text="", font=("Arial", 16), bg="skyblue")
result_label.pack(pady=20)

window.mainloop()
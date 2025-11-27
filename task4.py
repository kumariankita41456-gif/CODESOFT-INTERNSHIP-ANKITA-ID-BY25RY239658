import tkinter as tk
import random
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x450")
root.config(bg="#1e1e1e")

# Global scores
user_score = 0
computer_score = 0

# Choices
choices = ["Rock", "Paper", "Scissors"]

def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    # Determine result
    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Scissors" and computer_choice == "Paper") or \
         (user_choice == "Paper" and computer_choice == "Rock"):
        result = "🎉 You Win!"
        user_score += 1
    else:
        result = "❌ You Lose!"
        computer_score += 1

    # Update labels
    user_choice_label.config(text=f"You chose: {user_choice}")
    comp_choice_label.config(text=f"Computer chose: {computer_choice}")
    result_label.config(text=result)

    score_label.config(text=f"Score → You: {user_score} | Computer: {computer_score}")

def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    user_choice_label.config(text="You chose: ")
    comp_choice_label.config(text="Computer chose: ")
    result_label.config(text="Result will appear here")
    score_label.config(text="Score → You: 0 | Computer: 0")

# Title
title_label = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold"), bg="#1e1e1e", fg="white")
title_label.pack(pady=10)

# Result Labels
user_choice_label = tk.Label(root, text="You chose: ", font=("Arial", 14), bg="#1e1e1e", fg="lightblue")
user_choice_label.pack()

comp_choice_label = tk.Label(root, text="Computer chose: ", font=("Arial", 14), bg="#1e1e1e", fg="lightgreen")
comp_choice_label.pack()

result_label = tk.Label(root, text="Result will appear here", font=("Arial", 16), bg="#1e1e1e", fg="yellow")
result_label.pack(pady=10)

# Score Label
score_label = tk.Label(root, text="Score → You: 0 | Computer: 0", font=("Arial", 14), bg="#1e1e1e", fg="white")
score_label.pack(pady=10)

# Buttons Frame
btn_frame = tk.Frame(root, bg="#1e1e1e")
btn_frame.pack(pady=20)

# User choice buttons
tk.Button(btn_frame, text="Rock", width=10, font=("Arial", 14), command=lambda: play("Rock")).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="Paper", width=10, font=("Arial", 14), command=lambda: play("Paper")).grid(row=0, column=1, padx=10)
tk.Button(btn_frame, text="Scissors", width=10, font=("Arial", 14), command=lambda: play("Scissors")).grid(row=0, column=2, padx=10)

# Reset Button
tk.Button(root, text="Reset Game", font=("Arial", 14), width=15, bg="red", fg="white", command=reset_game).pack(pady=20)

# Start GUI
root.mainloop()

import tkinter as tk
import random

# Create Window #
window = tk.Tk()
window.title("Rock Paper Scissors!")
window.geometry("350x300")
window.configure(bg="White")



# Functions #

def play(player_choice):
    choices = [
        "Rock","Paper","Scissors"
    ]

    computer_choice = random.choice(choices)

    player_label.config(text="Player:  " + player_choice)
    computer_label.config(text="Computer:  " + computer_choice)

    if player_choice == computer_choice:
        result = "It's A Tie"

    elif player_choice == "Paper" and computer_choice == "Rock":
        result = "Player Wins!"
    
    elif player_choice == "Rock" and computer_choice == "Scissors":
        result = "Player Wins!"
    
    elif player_choice == "Scissors" and computer_choice == "Paper":
        result = "Player Wins!"

    else:
        result = "Computer Wins!"

    result_label.config(text=result)

# Heading #
heading = tk.Label(window, text="Rock Paper Scissors", font=("Sans",13, "bold"))
heading.pack(pady="5")

label = tk.Label(window, text="Pick One", font=("Arial", 12 ))
label.pack(pady="15")

# Buttons #

rock = tk.Button(window, text="Rock", width= 12, command= lambda:play("Rock"))
rock.pack(pady=10)

paper = tk.Button(window, text="Paper", width= 12, command= lambda:play("Paper"))
paper.pack(pady=10)

scissors = tk.Button(window, text="Scissors", width= 12, command= lambda:play("Scissors"))
scissors.pack(pady=10)

# Display #
player_label = tk.Label(window, text="Player")
player_label.pack(pady=5)

computer_label = tk.Label(window, text="Computer")
computer_label.pack(pady=5)

result_label = tk.Label(window, text="Result Will Come Here")
result_label.pack(pady=10)

window.mainloop()
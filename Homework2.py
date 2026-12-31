import tkinter as tk
import random

# Create Window #
window = tk.Tk()
window.title("Coin Toss")
window.geometry("350x300")
window.configure(bg="White")


# Functions 

def play(player_choice):
    choices = [
        "Heads","Tails"
    ]

    computer_choice = random.choice(choices)

    player_label.config(text="Player:  " + player_choice)
    computer_label.config(text="Computer:  " + computer_choice)

    if player_choice == computer_choice:
            result = "You Got It!"

    elif player_choice == "Heads" and computer_choice == "Tails":
          result = "It Was Tails"
    else:
          result = "It Was Heads"

    result_label.config(text=result)

 





# Heading #
heading = tk.Label(window, text="Filp A Coin", font=("Sans",13, "bold"))
heading.pack(pady="5")

label = tk.Label(window, text="Pick One", font=("Arial", 12 ))
label.pack(pady="15")

# Buttons #

heads = tk.Button(window, text="Heads", width= 12, command= lambda:play("Heads"))
heads.pack(pady=10)

tails = tk.Button(window, text="Tails", width= 12, command= lambda:play("Tails"))
tails.pack(pady=10)

# Display #


player_label = tk.Label(window, text="Player")
player_label.pack(pady=5)

computer_label = tk.Label(window, text="Computer")
computer_label.pack(pady=5)

result_label = tk.Label(window, text="Result Will Come Here")
result_label.pack(pady=10)




window.mainloop()
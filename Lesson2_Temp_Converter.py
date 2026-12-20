import tkinter as tk

# Create Window #
window = tk.Tk()
window.title("Temperature Converter")
window.geometry("350x300")
window.config(bg="White")

# Heading #

heading = tk.Label(window, text="Temperature Converter", font=("Comic Sans", 20, "bold"), bg="White", fg="Black")
heading.pack(pady="15")

# Input #

label = tk.Label(window, text="Enter Temperature In Celeisus", font=("Ariel", 15), bg = "White", fg= "Black")
label.pack(pady="15")

c_entry = tk.Entry(window, font=("Paprus", 15), bg= "White", fg="black")
c_entry.pack(pady="15")

def converter():
    c = float(c_entry.get())
    math = (c * 9/5) + 32

    label_result.config(
    text="Result: " + str(round(math, 2)) + " °F")


# Button #

converter_button = tk.Button(window, text="Convert", font=("Monospace Nerd Font", 15), bg="White", fg="Black", command= converter)
converter_button.pack(pady="15")

# Result #

label_result = tk.Label(window, text="Result:", font=("MonoSpace"), bg="White", fg="Black")
label_result.pack(pady="15")
    

window.mainloop()




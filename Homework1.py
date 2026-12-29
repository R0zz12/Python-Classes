import tkinter as tk

# Create Window #
window = tk.Tk()
window.title("Distance Converter")
window.geometry("350x300")
window.config(bg="White")

# Heading #
heading = tk.Label(window, text="Distance Converter", font=("Comic Sans", 20, "bold"), bg="White", fg="Black")
heading.pack(pady="15")

# Input #
label = tk.Label(window, text="Enter Miles:", font=("Ariel", 15), bg = "White", fg= "Black")
label.pack(pady="15")


m_entry = tk.Entry(window, font=("Paprus", 15), bg= "White", fg="black")
m_entry.pack(pady="15")

def converter():
    m = float(m_entry.get())
    math = (m * 1.609) 

    label_result.config(
       text="Result: " + str(round(math, 2)))
   
# Button #
converter_button = tk.Button(window, text="Convert", font=("Sans", 15), bg="White", fg="Black", command= converter)
converter_button.pack(pady="15")

# Result #

label_result = tk.Label(window, text="Result:", font=("MonoSpace"), bg="White", fg="Black")
label_result.pack(pady="15")
    

window.mainloop()


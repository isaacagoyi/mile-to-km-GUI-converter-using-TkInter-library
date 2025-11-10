from tkinter import *

def converter():
    mile_value = int(input.get())
    km_value = mile_value * 1.60934
    conversion_label["text"] = km_value


# Creating a window
window = Tk()
window.title("Mile to Km Converter")

# Creating labels
miles_label = Label(text="Miles")
miles_label.grid(column=3, row=1)

equals_label = Label(text="is equal to")
equals_label.grid(column=1, row=2)

conversion_label = Label(text="0")
conversion_label.grid(column=2, row=2)

km_label = Label(text="Km")
km_label.grid(column=3, row=2)

# Creating button
calc_button = Button(text="Calculate", command=converter)
calc_button.grid(column=2, row=3)


# Creating Entry
input = Entry()
input.grid(column=2, row=1)


window.mainloop()
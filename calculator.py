
import tkinter
import math

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "#FFFFFF"

row_count = len(button_values)
column_count = len(button_values[0])

# Window setup
window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)
window.configure(background=color_black)

# Calculator state
current_value = "0"
first_operand = None
operator = None
new_number = True


def update_display():
    label.config(text=current_value)


def format_number(number):
    if number == int(number):
        return str(int(number))
    return str(number)


def button_click(value):
    global current_value, first_operand, operator, new_number

    # Clear
    if value == "AC":
        current_value = "0"
        first_operand = None
        operator = None
        new_number = True

    # Change sign
    elif value == "+/-":
        if current_value != "0":
            if current_value.startswith("-"):
                current_value = current_value[1:]
            else:
                current_value = "-" + current_value

    # Percentage
    elif value == "%":
        current_value = format_number(float(current_value) / 100)
        new_number = True

    # Square root
    elif value == "√":
        number = float(current_value)

        if number < 0:
            current_value = "Error"
        else:
            current_value = format_number(math.sqrt(number))

        new_number = True

    # Operators
    elif value in ["+", "-", "×", "÷"]:
        first_operand = float(current_value)
        operator = value
        new_number = True

    # Equals
    elif value == "=":
        if first_operand is not None and operator is not None:
            second_operand = float(current_value)

            try:
                if operator == "+":
                    result = first_operand + second_operand
                elif operator == "-":
                    result = first_operand - second_operand
                elif operator == "×":
                    result = first_operand * second_operand
                elif operator == "÷":
                    if second_operand == 0:
                        current_value = "Error"
                        update_display()
                        return
                    result = first_operand / second_operand

                current_value = format_number(result)

            except Exception:
                current_value = "Error"

            first_operand = None
            operator = None
            new_number = True

    # Decimal point
    elif value == ".":
        if new_number:
            current_value = "0."
            new_number = False
        elif "." not in current_value:
            current_value += "."

    # Numbers
    else:
        if new_number or current_value == "0" or current_value == "Error":
            current_value = value
            new_number = False
        else:
            current_value += value

    update_display()


# Main frame
frame = tkinter.Frame(window, background=color_black)
frame.pack()

# Display
label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 45),
    anchor="e",
    background=color_black,
    foreground=color_white,
    width=5,
    padx=10
)

label.grid(
    row=0,
    column=0,
    columnspan=column_count,
    sticky="nsew"
)

# Buttons
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]

        if value in right_symbols:
            button_color = color_orange
            text_color = color_white
        elif value in top_symbols:
            button_color = color_light_gray
            text_color = color_black
        else:
            button_color = color_dark_gray
            text_color = color_white

        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 20),
            background=button_color,
            foreground=text_color,
            activebackground=button_color,
            activeforeground=text_color,
            width=4,
            height=1,
            borderwidth=0,
            command=lambda v=value: button_click(v)
        )

        button.grid(
            row=row + 1,
            column=column,
            sticky="nsew",
            padx=2,
            pady=2
        )

# Make the buttons expand evenly
for row in range(row_count + 1):
    frame.rowconfigure(row, weight=1)

for column in range(column_count):
    frame.columnconfigure(column, weight=1)

window.mainloop()

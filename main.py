import tkinter as tk
import ast
import operator

# Colours
NAVY = "#101B35"
DARK_NAVY = "#0B1428"
GOLD = "#D4AF37"
LIGHT_GOLD = "#F2D675"
CREAM = "#FFF8E7"
WHITE = "#FFFFFF"
GREY = "#AAB2C0"

expression = ""

# Window
root = tk.Tk()
root.title("Navy & Gold Calculator")
root.geometry("360x550")
root.resizable(False, False)
root.configure(bg=NAVY)

display_text = tk.StringVar(value="0")


# Safe calculation
def calculate(text):
    allowed = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            return allowed[type(node.op)](
                evaluate(node.left),
                evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed:
            return allowed[type(node.op)](evaluate(node.operand))

        raise ValueError("Invalid calculation")

    result = evaluate(ast.parse(text, mode="eval").body)

    if abs(result) > 1e15:
        raise ValueError("Number too large")

    return round(result, 10)


# Button actions
def press(value):
    global expression

    if value == "AC":
        expression = ""

    elif value == "DEL":
        expression = expression[:-1]

    elif value == "=":
        try:
            expression = str(calculate(expression))
        except Exception:
            expression = "Error"

    elif value == "%":
        try:
            expression = str(calculate(expression) / 100)
        except Exception:
            expression = "Error"

    else:
        if expression == "Error":
            expression = ""

        if value == "×":
            value = "*"
        elif value == "÷":
            value = "/"

        expression += value

    display_text.set(expression if expression else "0")


# Heading
tk.Label(
    root,
    text="GOLDEN CALCULATOR",
    font=("Georgia", 18, "bold"),
    bg=NAVY,
    fg=GOLD
).pack(pady=(20, 5))

tk.Label(
    root,
    text="Simple calculations. Elegant design.",
    font=("Arial", 9),
    bg=NAVY,
    fg=GREY
).pack(pady=(0, 15))


# Display
tk.Label(
    root,
    textvariable=display_text,
    font=("Arial", 25, "bold"),
    bg=CREAM,
    fg=NAVY,
    anchor="e",
    padx=15,
    height=2
).pack(fill="x", padx=20, pady=10)


# Buttons
button_frame = tk.Frame(root, bg=NAVY)
button_frame.pack(fill="both", expand=True, padx=15, pady=15)

buttons = [
    ["AC", "DEL", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]


def create_button(value, row, column):
    if value == "=":
        bg = GOLD
        fg = DARK_NAVY
    elif value in ["AC", "DEL", "%", "÷", "×", "-", "+"]:
        bg = "#263653"
        fg = LIGHT_GOLD
    else:
        bg = "#192947"
        fg = WHITE

    button = tk.Button(
        button_frame,
        text=value,
        font=("Arial", 16, "bold"),
        bg=bg,
        fg=fg,
        activebackground=LIGHT_GOLD,
        activeforeground=NAVY,
        relief="flat",
        cursor="hand2",
        command=lambda v=value: press(v)
    )

    button.grid(
        row=row,
        column=column,
        padx=5,
        pady=5,
        sticky="nsew",
        ipady=12
    )


for row in range(5):
    button_frame.rowconfigure(row, weight=1)

for column in range(4):
    button_frame.columnconfigure(column, weight=1)

for row, button_row in enumerate(buttons):
    for column, value in enumerate(button_row):
        if value == "0":
            button = tk.Button(
                button_frame,
                text=value,
                font=("Arial", 16, "bold"),
                bg="#192947",
                fg=WHITE,
                activebackground=LIGHT_GOLD,
                relief="flat",
                cursor="hand2",
                command=lambda: press("0")
            )
            button.grid(
                row=row,
                column=0,
                columnspan=2,
                padx=5,
                pady=5,
                sticky="nsew",
                ipady=12
            )

        elif value == ".":
            create_button(value, row, 2)

        elif value == "=":
            button = tk.Button(
                button_frame,
                text=value,
                font=("Arial", 16, "bold"),
                bg=GOLD,
                fg=DARK_NAVY,
                relief="flat",
                cursor="hand2",
                command=lambda: press("=")
            )
            button.grid(
                row=row,
                column=3,
                padx=5,
                pady=5,
                sticky="nsew",
                ipady=12
            )

        else:
            create_button(value, row, column)


# Footer
tk.Label(
    root,
    text="Designed with Python | Project 02",
    font=("Arial", 9),
    bg=NAVY,
    fg=GOLD
).pack(pady=(0, 12))


# Keyboard support
def keyboard_input(event):
    key = event.char

    if key in "0123456789.+-*/":
        press(key)

    elif event.keysym == "Return":
        press("=")

    elif event.keysym == "BackSpace":
        press("DEL")

    elif event.keysym == "Escape":
        press("AC")


root.bind("<Key>", keyboard_input)

root.mainloop()
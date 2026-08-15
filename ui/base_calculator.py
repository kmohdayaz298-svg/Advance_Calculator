import tkinter as tk

from logic.evaluator import evaluate_expression
from ui.styles import COLORS, FONTS


class BaseCalculatorFrame(tk.Frame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(
            bg=COLORS["window_bg"]
        )

        # Calculator display
        self.expression_entry = tk.Entry(

            self,

            justify="right",

            font=FONTS["entry"],

            bg=COLORS["entry_bg"],

            fg=COLORS["entry_fg"],

            insertbackground=COLORS["entry_fg"],

            bd=1,

            relief="flat"
        )

        self.expression_entry.grid(

            row=0,

            column=0,

            columnspan=4,

            padx=2,

            pady=2,

            sticky="nsew"
        )

        # Keyboard shortcuts
        self.expression_entry.bind(
            "<Return>",
            self.evaluate
        )

        self.expression_entry.bind(
            "<Escape>",
            self.clear_expression
        )

    def create_buttons(self, buttons):

        for row_index, row in enumerate(buttons):

            for column_index, text in enumerate(row):

                button_command = self.get_button_command(text)

                if text == "=":

                    button_bg = COLORS["accent_bg"]

                    button_fg = COLORS["accent_fg"]

                else:

                    button_bg = COLORS["button_bg"]

                    button_fg = COLORS["button_fg"]

                button = tk.Button(

                    self,

                    text=text,

                    command=button_command,

                    bg=button_bg,

                    fg=button_fg,

                    activebackground=COLORS["accent_bg"],

                    activeforeground=COLORS["accent_fg"],

                    font=FONTS["main"],

                    bd=0
                )

                button.grid(

                    row=row_index + 1,

                    column=column_index,

                    padx=1,

                    pady=1,

                    sticky="nsew"
                )

    def get_button_command(self, text):

        if text == "A":

            return self.clear_expression

        elif text == "=":

            return self.evaluate

        elif text == "⌫":

            return self.backspace

        return lambda value=text: self.add_to_expression(value)

    # Add value into expression
    def add_to_expression(self, value):

        self.expression_entry.insert(
            tk.END,
            value
        )

        self.expression_entry.focus_set()

    # Clear expression
    def clear_expression(self, event=None):

        self.expression_entry.delete(
            0,
            tk.END
        )

        self.expression_entry.focus_set()

    # Remove last character
    def backspace(self):

        current_expression = self.expression_entry.get()

        new_expression = current_expression[:-1]

        self.expression_entry.delete(
            0,
            tk.END
        )

        self.expression_entry.insert(
            0,
            new_expression
        )

        self.expression_entry.focus_set()

    # Evaluate expression
    def evaluate(self, event=None):

        try:

            expression = self.expression_entry.get()

            result = evaluate_expression(expression)

            self.expression_entry.delete(
                0,
                tk.END
            )

            self.expression_entry.insert(
                0,
                str(result)
            )

        except Exception:

            self.expression_entry.delete(
                0,
                tk.END
            )

            self.expression_entry.insert(
                0,
                "ERROR"
            )
import tkinter as tk

from ui.standard_mode import StandardCalculatorFrame
from ui.scientific_mode import ScientificCalculatorFrame
from ui.styles import COLORS


class CalculatorApp(tk.Tk):

    def __init__(self):

        super().__init__()

        # Main window
        self.title("Calculator")
        self.geometry("320x450")
        self.minsize(300, 400)

        self.configure(
            bg=COLORS["window_bg"]
        )

        # Responsive grid
        self.grid_rowconfigure(1, weight=1)

        for i in range(4):

            self.grid_columnconfigure(i, weight=1)

        # Standard mode button
        self.standard_button = tk.Button(

            self,

            text="Standard Mode",

            command=self.show_standard_mode,

            bg=COLORS["button_bg"],

            fg=COLORS["button_fg"],

            activebackground=COLORS["accent_bg"],

            activeforeground=COLORS["accent_fg"],

            font=("Segoe UI", 11),

            relief="flat",

            bd=0,

            highlightthickness=0,

            cursor="hand2",

            padx=4,

            pady=2
        )

        self.standard_button.grid(

            row=0,

            column=0,

            columnspan=2,

            sticky="nsew",

            padx=(5, 2),

            pady=(1, 0)
        )

        # Scientific mode button
        self.scientific_button = tk.Button(

            self,

            text="Scientific Mode",

            command=self.show_scientific_mode,

            bg=COLORS["button_bg"],

            fg=COLORS["button_fg"],

            activebackground=COLORS["accent_bg"],

            activeforeground=COLORS["accent_fg"],

            font=("Segoe UI", 11),

            relief="flat",

            bd=0,

            highlightthickness=0,

            cursor="hand2",

            padx=4,

            pady=2
        )

        self.scientific_button.grid(

            row=0,

            column=2,

            columnspan=2,

            sticky="nsew",

            padx=(2, 5),

            pady=(1, 0)
        )

        # Calculator frames
        self.standard_frame = StandardCalculatorFrame(self)

        self.scientific_frame = ScientificCalculatorFrame(self)

        # Show standard calculator initially
        self.standard_frame.grid(

            row=1,

            column=0,

            columnspan=4,

            sticky="nsew",

            padx=5,

            pady=(2, 5)
        )
        
    # Show standard calculator
    def show_standard_mode(self, event=None):

        self.scientific_frame.grid_forget()

        self.standard_frame.grid(

            row=1,

            column=0,

            columnspan=4,

            sticky="nsew",

            padx=5,

            pady=(2, 5)
        )

    # Show scientific calculator
    def show_scientific_mode(self, event=None):

        self.standard_frame.grid_forget()

        self.scientific_frame.grid(

            row=1,

            column=0,

            columnspan=4,

            sticky="nsew",

            padx=5,

            pady=(2, 5)
        )
    
   
from ui.base_calculator import BaseCalculatorFrame


class StandardCalculatorFrame(BaseCalculatorFrame):

    def __init__(self, parent):

        super().__init__(parent)

        # Standard calculator button layout
        buttons = [

            ["A", "(", ")", "/"],

            ["7", "8", "9", "*"],

            ["4", "5", "6", "-"],

            ["1", "2", "3", "+"],

            [".", "0", "=", "⌫"]
        ]

        # Create calculator buttons
        self.create_buttons(buttons)

        # Responsive grid resizing
        for i in range(6):

            self.grid_rowconfigure(
                i,
                weight=1
            )

        for i in range(4):

            self.grid_columnconfigure(
                i,
                weight=1
            )
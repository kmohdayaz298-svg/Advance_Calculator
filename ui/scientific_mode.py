from ui.base_calculator import BaseCalculatorFrame


class ScientificCalculatorFrame(BaseCalculatorFrame):

    def __init__(self, parent):

        super().__init__(parent)

        # Scientific symbol mappings
        self.scientific_map = {

            "^": "**",

            "π": "math.pi",

            "√": "math.sqrt(",

            "sin": "math.sin(",

            "cos": "math.cos(",

            "tan": "math.tan(",

            "log": "math.log10(",

            "ln": "math.log("
        }

        # Scientific calculator button layout
        buttons = [

            ["sin", "cos", "tan", "√"],

            ["log", "ln", "^", "π"],

            ["A", "(", ")", "/"],

            ["7", "8", "9", "*"],

            ["4", "5", "6", "-"],

            ["1", "2", "3", "+"],

            [".", "0", "=", "⌫"]
        ]

        # Create calculator buttons
        self.create_buttons(buttons)

        # Responsive grid resizing
        for i in range(8):

            self.grid_rowconfigure(
                i,
                weight=1
            )

        for i in range(4):

            self.grid_columnconfigure(
                i,
                weight=1
            )

    # Return scientific button behavior
    def get_button_command(self, text):

        if text in self.scientific_map:

            return (

                lambda value=text:

                self.add_to_expression(
                    self.scientific_map[value]
                )
            )

        return super().get_button_command(text)
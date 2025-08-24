from typing import Union
from turtle_patterns import TurtlePatterns
from turtle_controls import TurtleControls
import turtle


class TurtleGraphicsShowcase:

    def __init__(self):
        """Initialize the turtle graphics showcase."""
        self.setup_config()
        self.setup_screen()
        self.setup_patterns()
        self.setup_controls()

    def setup_config(self) -> None:
        self.bgcolor: str = "black"
        self.animation_speed: int = 5
        self.current_mode: str = "Welcome"
        self.current_top_message: Union[str, None] = None
        self.top_message_font: tuple[str, int, str] = ("Arial", 10, "normal")
        self.top_message_color: str = "white"

    def setup_screen(self) -> None:
        """Setup the turtle screen with optimal settings."""
        self.screen = turtle.Screen()
        self.screen.bgcolor(self.bgcolor)
        self.screen.title("Interactive Turtle Graphics Showcase")
        self.screen.setup(width=1000, height=800)
        self.screen.colormode(255)

        # Create turtle instance
        self.turtle = turtle.Turtle()
        self.turtle.speed(self.animation_speed)
        self.turtle.shape("turtle")
        self.turtle.color("white")

        # Hide turtle initially for cleaner drawing
        self.turtle.hideturtle()

        # Create turtle instance for top message
        self.top_message_turtle = turtle.Turtle()
        self.top_message_turtle.speed(0)
        self.top_message_turtle.color(self.top_message_color)
        self.top_message_turtle.penup()

        # Hide turtle initially for cleaner writing
        self.top_message_turtle.hideturtle()

    def setup_controls(self) -> None:
        self.controls = TurtleControls(self.screen, self.turtle, self.patterns)

    def setup_patterns(self) -> None:
        self.patterns = TurtlePatterns(self.turtle)

    def display_welcome_message(self):
        """Display welcome message and instructions."""
        self.turtle.clear()
        self.turtle.penup()
        self.turtle.goto(0, 300)
        self.turtle.color("cyan")

        # Title
        self.turtle.write("🐢 TURTLE GRAPHICS SHOWCASE 🐢",
                          align="center",
                          font=("Arial", 24, "bold"))

        # Instructions
        instructions = [
            "", "Press the following keys to see different patterns:", "",
            "1 - Colorful Spirals", "2 - Geometric Shapes", "3 - Fractal Tree",
            "4 - Flower Pattern", "5 - Rainbow Spiral", "6 - Mandala Pattern",
            "", "c - Clear Screen", "SPACE - Toggle Speed", "q - Quit", "",
            "Press any number key to start!"
        ]

        y_pos = 250
        for instruction in instructions:
            self.turtle.goto(0, y_pos)
            color = "yellow" if instruction.startswith(
                ("1", "2", "3", "4", "5",
                 "6")) else "orange" if instruction.startswith(
                     ("c", "SPACE", "q")) else "white"

            self.turtle.color(color)
            self.turtle.write(instruction,
                              align="center",
                              font=("Arial", 14, "normal"))
            y_pos -= 25

    def toggle_speed(self):
        """Toggle between different animation speeds."""
        speeds = [1, 5, 10, 0]  # 0 is fastest
        current_index = speeds.index(self.animation_speed)
        self.animation_speed = speeds[(current_index + 1) % len(speeds)]
        self.turtle.speed(self.animation_speed)

        # Display speed change notification
        self._rewrite_top_message()
        # self.turtle.penup()
        # self._go_to_top_left()
        # self.turtle.color("lime")
        # speed_text = "Fastest" if self.animation_speed == 0 else f"Speed: {self.animation_speed}"
        # self.turtle.write(f"🚀 {speed_text}", font=("Arial", 12, "bold"))

    def clear_screen(self):
        """Clear the screen and show current mode."""
        self.turtle.clear()
        self.turtle.penup()
        self._rewrite_top_message()

    def run(self):
        """Main application loop."""
        try:
            self.display_welcome_message()

            # Setup keyboard bindings
            self.screen.listen()
            self.screen.onkey(lambda: self.draw_pattern(1), "1")
            self.screen.onkey(lambda: self.draw_pattern(2), "2")
            self.screen.onkey(lambda: self.draw_pattern(3), "3")
            self.screen.onkey(lambda: self.draw_pattern(4), "4")
            self.screen.onkey(lambda: self.draw_pattern(5), "5")
            self.screen.onkey(lambda: self.draw_pattern(6), "6")
            self.screen.onkey(self.clear_and_welcome, "c")
            self.screen.onkey(self.toggle_speed, "space")
            self.screen.onkey(self.quit_app, "q")

            # Keep the window open
            self.screen.mainloop()

        except Exception as e:
            print(f"Error running turtle graphics: {e}")
            self.screen.bye()

    def draw_pattern(self, pattern_number):
        """Draw the specified pattern."""
        pattern_names = {
            1: "Colorful Spirals",
            2: "Geometric Shapes",
            3: "Fractal Tree",
            4: "Flower Pattern",
            5: "Rainbow Spiral",
            6: "Mandala Pattern"
        }

        self.current_mode = pattern_names.get(pattern_number, "Unknown")
        self.clear_screen()

        try:
            if pattern_number == 1:
                self.patterns.draw_colorful_spirals()
            elif pattern_number == 2:
                self.patterns.draw_geometric_shapes()
            elif pattern_number == 3:
                self.patterns.draw_fractal_tree()
            elif pattern_number == 4:
                self.patterns.draw_flower_pattern()
            elif pattern_number == 5:
                self.patterns.draw_rainbow_spiral()
            elif pattern_number == 6:
                self.patterns.draw_mandala_pattern()

        except Exception as e:
            self.turtle.penup()
            self.turtle.goto(0, 0)
            self.turtle.color("red")
            self.turtle.write(f"Error drawing pattern: {e}",
                              align="center",
                              font=("Arial", 12, "normal"))

    def clear_and_welcome(self):
        """Clear screen and return to welcome message."""
        self.current_mode = "Welcome"
        self.display_welcome_message()

    def quit_app(self):
        """Safely quit the application."""
        try:
            self.screen.bye()
        except:
            pass

    def _rewrite_top_message(self) -> None:
        self.top_message_turtle.penup()
        self.top_message_turtle.goto(-480, 380)

        self.top_message_turtle.clear()

        speed_text = "Fastest" if self.animation_speed == 0 else str(
            self.animation_speed)
        self.current_top_message = f"Mode: {self.current_mode} | Speed: {speed_text}"

        self.top_message_turtle.color(self.top_message_color)
        self.top_message_turtle.write(self.current_top_message,
                                      font=self.top_message_font)

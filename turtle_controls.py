"""
Turtle Controls and Event Handling
==================================

This module handles keyboard input and user interaction for the turtle graphics showcase.
It provides a clean interface for controlling the turtle and switching between patterns.
"""

import turtle


class TurtleControls:
    def __init__(self, screen, turtle_instance, patterns):
        """Initialize turtle controls."""
        self.screen = screen
        self.turtle = turtle_instance
        self.patterns = patterns
        self.setup_controls()
        
    def setup_controls(self):
        """Setup keyboard event handlers."""
        self.screen.listen()
        
        # Enable keyboard focus
        self.screen.onclick(self._focus_screen)
        
    def _focus_screen(self, x, y):
        """Helper to maintain keyboard focus on screen clicks."""
        self.screen.listen()
        
    def display_help(self):
        """Display help information on screen."""
        help_text = [
            "🎮 CONTROLS HELP 🎮",
            "",
            "Number Keys (1-6): Select drawing patterns",
            "1 - Colorful Spirals", 
            "2 - Geometric Shapes",
            "3 - Fractal Tree",
            "4 - Flower Pattern", 
            "5 - Rainbow Spiral",
            "6 - Mandala Pattern",
            "",
            "Other Controls:",
            "C - Clear screen",
            "SPACE - Toggle animation speed", 
            "Q - Quit application",
            "H - Show this help",
            "",
            "Click anywhere to dismiss this help"
        ]
        
        # Save current turtle state
        current_pos = self.turtle.position()
        current_heading = self.turtle.heading()
        current_color = self.turtle.pencolor()
        
        # Display help
        self.turtle.clear()
        self.turtle.penup()
        self.turtle.goto(0, 300)
        self.turtle.color("cyan")
        
        y_pos = 300
        for line in help_text:
            self.turtle.goto(0, y_pos)
            if line.startswith("🎮"):
                self.turtle.color("yellow")
                font = ("Arial", 18, "bold")
            elif line.startswith(("1", "2", "3", "4", "5", "6")):
                self.turtle.color("lightgreen")
                font = ("Arial", 12, "normal")
            elif line.startswith(("Other", "Number")):
                self.turtle.color("orange")
                font = ("Arial", 14, "bold")
            elif line.startswith(("C", "SPACE", "Q", "H")):
                self.turtle.color("lightblue")
                font = ("Arial", 12, "normal")
            else:
                self.turtle.color("white")
                font = ("Arial", 11, "normal")
                
            self.turtle.write(line, align="center", font=font)
            y_pos -= 25
            
        # Setup click to dismiss
        self.screen.onclick(self._dismiss_help)
        
    def _dismiss_help(self, x, y):
        """Dismiss help screen and return to main view."""
        self.turtle.clear()
        # Remove the click handler
        self.screen.onclick(self._focus_screen)
        
    def get_current_position(self):
        """Get current turtle position."""
        return self.turtle.position()
        
    def save_turtle_state(self):
        """Save current turtle state."""
        return {
            'position': self.turtle.position(),
            'heading': self.turtle.heading(),
            'color': self.turtle.pencolor(),
            'width': self.turtle.width(),
            'speed': self.turtle.speed()
        }
        
    def restore_turtle_state(self, state):
        """Restore turtle to a saved state."""
        self.turtle.penup()
        self.turtle.goto(state['position'])
        self.turtle.setheading(state['heading'])
        self.turtle.color(state['color'])
        self.turtle.width(state['width'])
        self.turtle.speed(state['speed'])
        self.turtle.pendown()
        
    def reset_turtle(self):
        """Reset turtle to default state."""
        self.turtle.reset()
        self.turtle.hideturtle()
        self.turtle.speed(5)
        self.turtle.color("white")
        
    def center_turtle(self):
        """Move turtle to center of screen."""
        self.turtle.penup()
        self.turtle.home()
        self.turtle.pendown()
        
    def random_position(self):
        """Move turtle to a random position on screen."""
        import random
        x = random.randint(-400, 400)
        y = random.randint(-300, 300)
        self.turtle.penup()
        self.turtle.goto(x, y)
        self.turtle.pendown()
        
    def set_drawing_mode(self, mode):
        """Set turtle drawing mode (e.g., 'logo', 'world', 'standard')."""
        try:
            self.screen.mode(mode)
        except:
            pass  # Ignore if mode is not supported
            
    def toggle_pen(self):
        """Toggle pen up/down state."""
        if self.turtle.isdown():
            self.turtle.penup()
        else:
            self.turtle.pendown()
            
    def change_background_color(self, color=None):
        """Change screen background color."""
        if color is None:
            import random
            colors = ["black", "navy", "darkblue", "darkgreen", "darkred", "darkviolet"]
            color = random.choice(colors)
        self.screen.bgcolor(color)
        
    def take_screenshot(self, filename="turtle_art.eps"):
        """Save current turtle graphics as PostScript file."""
        try:
            self.screen.getcanvas().postscript(file=filename)
            # Display confirmation
            self.turtle.penup()
            self.turtle.goto(-480, -380)
            self.turtle.color("lime")
            self.turtle.write(f"💾 Saved as {filename}", font=("Arial", 10, "normal"))
        except Exception as e:
            # Display error
            self.turtle.penup()
            self.turtle.goto(-480, -380)
            self.turtle.color("red")
            self.turtle.write(f"❌ Save failed: {e}", font=("Arial", 10, "normal"))

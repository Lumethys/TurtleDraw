"""
Turtle Pattern Drawing Functions
===============================

This module contains various drawing pattern functions for the turtle graphics showcase.
Each function creates a different visual pattern using turtle graphics.
"""

import turtle
import math
import random


class TurtlePatterns:
    def __init__(self, turtle_instance):
        """Initialize with a turtle instance."""
        self.turtle = turtle_instance
        
    def draw_colorful_spirals(self):
        """Draw multiple colorful spirals with different parameters."""
        self.turtle.penup()
        self.turtle.goto(0, 0)
        self.turtle.pendown()
        
        colors = ["red", "orange", "yellow", "green", "blue", "purple", "pink", "cyan"]
        
        for i in range(8):
            self.turtle.color(colors[i % len(colors)])
            self.turtle.width(2)
            
            # Create spiral
            for j in range(100):
                self.turtle.forward(j * 2)
                self.turtle.right(91)
                
            # Move to new starting position
            self.turtle.penup()
            angle = (360 / 8) * i
            x = 150 * math.cos(math.radians(angle))
            y = 150 * math.sin(math.radians(angle))
            self.turtle.goto(x, y)
            self.turtle.pendown()
            self.turtle.setheading(angle)
            
    def draw_geometric_shapes(self):
        """Draw various geometric shapes in a pattern."""
        shapes = [
            (self._draw_polygon, 3, "red"),      # Triangle
            (self._draw_polygon, 4, "orange"),   # Square  
            (self._draw_polygon, 5, "yellow"),   # Pentagon
            (self._draw_polygon, 6, "green"),    # Hexagon
            (self._draw_polygon, 8, "blue"),     # Octagon
            (self._draw_star, 5, "purple"),      # Star
        ]
        
        positions = [
            (-200, 200), (0, 200), (200, 200),
            (-200, -100), (0, -100), (200, -100)
        ]
        
        for i, (shape_func, sides, color) in enumerate(shapes):
            if i < len(positions):
                x, y = positions[i]
                self.turtle.penup()
                self.turtle.goto(x, y)
                self.turtle.pendown()
                self.turtle.color(color)
                self.turtle.width(3)
                shape_func(sides, 80)
                
    def _draw_polygon(self, sides, size):
        """Helper function to draw a regular polygon."""
        angle = 360 / sides
        for _ in range(sides):
            self.turtle.forward(size)
            self.turtle.right(angle)
            
    def _draw_star(self, points, size):
        """Helper function to draw a star."""
        angle = 180 - (180 / points)
        for _ in range(points):
            self.turtle.forward(size)
            self.turtle.right(angle)
            
    def draw_fractal_tree(self):
        """Draw a colorful fractal tree."""
        self.turtle.penup()
        self.turtle.goto(0, -300)
        self.turtle.pendown()
        self.turtle.setheading(90)
        self.turtle.color("brown")
        self.turtle.width(8)
        
        self._fractal_branch(120, 8)
        
    def _fractal_branch(self, length, width):
        """Recursive function to draw fractal tree branches."""
        if length < 20:
            # Draw leaves
            leaf_colors = ["green", "lightgreen", "darkgreen", "lime"]
            self.turtle.color(random.choice(leaf_colors))
            self.turtle.width(2)
            self.turtle.forward(length)
            self.turtle.backward(length)
            return
            
        # Draw branch
        branch_colors = ["brown", "saddlebrown", "sienna"]
        self.turtle.color(random.choice(branch_colors))
        self.turtle.width(width)
        self.turtle.forward(length)
        
        # Right branch
        self.turtle.right(30)
        self._fractal_branch(length * 0.7, max(1, width - 1))
        
        # Left branch  
        self.turtle.left(60)
        self._fractal_branch(length * 0.7, max(1, width - 1))
        
        # Return to original position
        self.turtle.right(30)
        self.turtle.backward(length)
        
    def draw_flower_pattern(self):
        """Draw a beautiful flower pattern."""
        self.turtle.penup()
        self.turtle.goto(0, 0)
        self.turtle.pendown()
        
        # Draw flower petals
        colors = ["red", "pink", "magenta", "violet", "purple"]
        
        for i in range(36):
            self.turtle.color(colors[i % len(colors)])
            self.turtle.width(2)
            
            # Draw petal
            self.turtle.circle(100, 60)
            self.turtle.left(120)
            self.turtle.circle(100, 60)
            self.turtle.left(120)
            
            # Rotate for next petal
            self.turtle.right(10)
            
        # Draw center
        self.turtle.penup()
        self.turtle.goto(0, -20)
        self.turtle.pendown()
        self.turtle.color("yellow")
        self.turtle.begin_fill()
        self.turtle.circle(20)
        self.turtle.end_fill()
        
    def draw_rainbow_spiral(self):
        """Draw a colorful rainbow spiral."""
        self.turtle.penup()
        self.turtle.goto(0, 0)
        self.turtle.pendown()
        self.turtle.width(3)
        
        # Create rainbow colors by cycling through hue
        for i in range(500):
            # Calculate RGB values for rainbow effect
            hue = (i * 2) % 360
            r, g, b = self._hsv_to_rgb(hue, 1.0, 1.0)
            self.turtle.color(r, g, b)
            
            self.turtle.forward(i * 0.5)
            self.turtle.right(91)
            
    def _hsv_to_rgb(self, h, s, v):
        """Convert HSV color to RGB."""
        h = h / 360.0
        i = int(h * 6.0)
        f = (h * 6.0) - i
        p = v * (1.0 - s)
        q = v * (1.0 - s * f)
        t = v * (1.0 - s * (1.0 - f))
        
        i = i % 6
        if i == 0: r, g, b = v, t, p
        elif i == 1: r, g, b = q, v, p
        elif i == 2: r, g, b = p, v, t
        elif i == 3: r, g, b = p, q, v
        elif i == 4: r, g, b = t, p, v
        elif i == 5: r, g, b = v, p, q
        
        return int(r * 255), int(g * 255), int(b * 255)
        
    def draw_mandala_pattern(self):
        """Draw an intricate mandala pattern."""
        self.turtle.penup()
        self.turtle.goto(0, 0)
        self.turtle.pendown()
        self.turtle.width(2)
        
        # Draw multiple layers of the mandala
        colors = ["red", "orange", "yellow", "green", "blue", "purple"]
        
        # Outer layer - petals
        for i in range(12):
            self.turtle.color(colors[i % len(colors)])
            self._draw_mandala_petal(150, 60)
            self.turtle.right(30)
            
        # Middle layer - smaller petals
        for i in range(24):
            self.turtle.color(colors[(i + 2) % len(colors)])
            self._draw_mandala_petal(80, 40)
            self.turtle.right(15)
            
        # Inner layer - center pattern
        for i in range(36):
            self.turtle.color(colors[(i + 4) % len(colors)])
            self.turtle.forward(40)
            self.turtle.backward(40)
            self.turtle.right(10)
            
        # Center circle
        self.turtle.color("gold")
        self.turtle.begin_fill()
        self.turtle.circle(15)
        self.turtle.end_fill()
        
    def _draw_mandala_petal(self, size, angle):
        """Helper function to draw a mandala petal."""
        self.turtle.circle(size, angle)
        self.turtle.left(180 - angle)
        self.turtle.circle(size, angle)
        self.turtle.left(180 - angle)

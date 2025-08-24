#!/usr/bin/env python3
"""
Interactive Turtle Graphics Showcase
====================================

A comprehensive turtle graphics project demonstrating various drawing patterns,
animations, and interactive controls.

Controls:
- Press '1' for Spiral Patterns
- Press '2' for Geometric Shapes
- Press '3' for Fractal Tree
- Press '4' for Flower Pattern
- Press '5' for Rainbow Spiral
- Press '6' for Mandala Pattern
- Press 'c' to Clear Screen
- Press 'q' to Quit
- Press 'SPACE' to toggle animation speed
"""

from turtle_graphics_showcase import TurtleGraphicsShowcase

def main():
    """Main entry point for the application."""
    print("🐢 Starting Turtle Graphics Showcase...")
    print("Close the graphics window or press 'q' to quit.")

    try:
        app = TurtleGraphicsShowcase()
        app.run()
    except KeyboardInterrupt:
        print("\n👋 Goodbye! Thanks for using Turtle Graphics Showcase!")
    except Exception as e:
        print(f"❌ Application error: {e}")
    finally:
        print("🔚 Application closed.")


if __name__ == "__main__":
    main()

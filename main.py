import tkinter as tk

def close_app(event):
    """
    Close the window instance.
    """
    event.widget.destroy()

def main():
    # Initialize main window
    root = tk.Tk()
    # Configure window to be fullscreen
    root.attributes('-fullscreen', True)
    # Set background to black
    root.configure(background='black')
    # Bind Escape key to the close function
    root.bind('<Escape>', close_app)
    # Remove the mouse cursor
    root.config(cursor="none")
    # Focus the window
    root.focus_force()
    # Start the application loop
    root.mainloop()

if __name__ == "__main__":
    main()
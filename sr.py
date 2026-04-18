import tkinter as tk

# Function to update the color preview
def update_color(event=None):
    r = red_slider.get()
    g = green_slider.get()
    b = blue_slider.get()
    t= same_slider.get()

    # Convert RGB to hex
    hex_color = f"#{r:02x}{g:02x}{b:02x}"

    # Update the color display
    color_display.config(bg=hex_color)

    # Update the hex label
    hex_label.config(text=f"Hex Code: {hex_color.upper()}")

# Main window
root = tk.Tk()
root.title("Color Mixer")
root.geometry("400x350")

# Sliders
red_slider = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="Red", command=update_color)
green_slider = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="Green", command=update_color)
blue_slider = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="Blue", command=update_color)
same_slider = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="does nothing", command=update_color)

red_slider.pack(pady=5)
green_slider.pack(pady=5)
blue_slider.pack(pady=5)
same_slider.pack(pady=5)
color_display = tk.Frame(root, width=200, height=100, bg="#000000")
color_display.pack(pady=20)

# Hex code label
hex_label = tk.Label(root, text="Hex Code: #000000", font=("Arial", 100))
hex_label.pack()

root.mainloop()
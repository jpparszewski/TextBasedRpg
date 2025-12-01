import tkinter as tk
from tkinter import ttk

# --- 1. Setup the main window ---
root = tk.Tk()
root.title("Game Interface")
# Set a minimum size that roughly respects the ratios
root.geometry("800x600") 

# Configure the main window grid to hold our two main columns (Left and Right)
# Column 0 (Left) gets 70% of the horizontal space
root.grid_columnconfigure(0, weight=7) 
# Column 1 (Right) gets 30% of the horizontal space
root.grid_columnconfigure(1, weight=3) 
# Row 0 gets 100% of the vertical space
root.grid_rowconfigure(0, weight=1) 


# --- 2. Create Frames for the main sections ---

# 2a. Left Panel (Column 0, Row 0)
# This Frame will contain the Grid and Terminal sections.
left_panel = tk.Frame(root, bg="#333333", borderwidth=2, relief="groove")
left_panel.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
# Configure its internal grid for the Grid (top) and Terminal (bottom) sections
left_panel.grid_columnconfigure(0, weight=1)
# Grid (top) gets more vertical space (e.g., 60%)
left_panel.grid_rowconfigure(0, weight=6) 
# Terminal (bottom) gets less vertical space (e.g., 40%)
left_panel.grid_rowconfigure(1, weight=4) 


# 2b. Right Panel (Column 1, Row 0)
# This Frame will contain the Player Status and Buttons sections.
right_panel = tk.Frame(root, bg="#666666", borderwidth=2, relief="groove")
right_panel.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
# Configure its internal grid for Status (top) and Buttons (bottom) sections
right_panel.grid_columnconfigure(0, weight=1)
# Status (top) gets slightly more vertical space (e.g., 55%)
right_panel.grid_rowconfigure(0, weight=55) 
# Buttons (bottom) gets slightly less vertical space (e.g., 45%)
right_panel.grid_rowconfigure(1, weight=45)


# --- 3. Populate the Left Panel ---

# Top-Left: Grid (Map) Section
grid_frame = tk.Frame(left_panel, bg="white", borderwidth=1, relief="solid")
grid_frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
grid_label = tk.Label(grid_frame, text="Grid will be here (map of game including showing where player is)", 
                      bg="white", wraplength=350, justify=tk.CENTER, font=('Arial', 12, 'bold'))
grid_label.pack(expand=True, fill="both")


# Bottom-Left: Terminal / Console Section
terminal_frame = tk.Frame(left_panel, bg="#222222", borderwidth=1, relief="solid")
terminal_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
# Use a Text widget for console output
terminal_text = tk.Text(terminal_frame, bg="#222222", fg="#00FF00", font=('Courier New', 10), wrap=tk.WORD)
terminal_text.insert(tk.END, "Terminal / Console output messages...\n> Ready.")
terminal_text.pack(expand=True, fill="both")


# --- 4. Populate the Right Panel (Corrected Section) ---

# Bottom-Right: Buttons Section
buttons_frame = tk.Frame(right_panel, bg="#DDDDDD", borderwidth=1, relief="solid")
buttons_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
# Use a sub-Frame for better button layout control
control_panel = tk.Frame(buttons_frame, bg="#DDDDDD")

# CHANGE 1: Use grid() to place control_panel inside buttons_frame
control_panel.grid(row=0, column=0, sticky="nsew", padx=5, pady=5) 
buttons_frame.grid_columnconfigure(0, weight=1)
buttons_frame.grid_rowconfigure(0, weight=1)

# Control Buttons (Directional)
# CHANGE 2: Convert the first Label from pack() to grid()
tk.Label(control_panel, text="Buttons for controls (left, right, up, down)", bg="#DDDDDD").grid(row=0, column=0, columnspan=3)

# Configure control_panel's grid columns
control_panel.grid_columnconfigure((0, 1, 2), weight=1)

# Place Directional Buttons using grid()
tk.Button(control_panel, text="UP", width=5).grid(row=1, column=1, padx=2, pady=2)
tk.Button(control_panel, text="LEFT", width=5).grid(row=2, column=0, padx=2, pady=2)
tk.Button(control_panel, text="DOWN", width=5).grid(row=2, column=1, padx=2, pady=2)
tk.Button(control_panel, text="RIGHT", width=5).grid(row=2, column=2, padx=2, pady=2)

# Options Buttons
# CHANGE 3: Convert the second Label from grid() (previously placed) to grid() with correct row
tk.Label(control_panel, text="Additional 4 buttons (options TBC)", bg="#DDDDDD", pady=10).grid(row=3, column=0, columnspan=3)
tk.Button(control_panel, text="OPT 1", width=6).grid(row=4, column=0, padx=2, pady=2)
tk.Button(control_panel, text="OPT 2", width=6).grid(row=4, column=1, padx=2, pady=2)
tk.Button(control_panel, text="OPT 3", width=6).grid(row=5, column=0, padx=2, pady=2)
tk.Button(control_panel, text="OPT 4", width=6).grid(row=5, column=1, padx=2, pady=2)


# --- 5. Run the application ---
root.mainloop()
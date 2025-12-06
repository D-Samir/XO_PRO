import tkinter as tk
from tkinter import messagebox, simpledialog 
from PIL import Image, ImageTk 
import os
import simpleaudio as sa 
from gtts import gTTS

player_names = {'X': 'Player X', 'O': 'Player O'}
current_player_symbol = 'X'
board = [""] * 9 
buttons = [] 

x_photo = None
o_photo = None
empty_photo = None
root = tk.Tk()

def get_player_names():
    global player_names
    
    name_x = simpledialog.askstring(
        "Enter Player Name", 
        "Please enter the name for Player X:",
        parent=root
    )
    name_o = simpledialog.askstring(
        "Enter Player Name", 
        "Please enter the name for Player O:",
        parent=root
    )
    
    if name_x and name_x.strip():
        player_names['X'] = name_x.strip()
    if name_o and name_o.strip():
        player_names['O'] = name_o.strip()

def play_winner_sound(winner):
    temp_file = "temp_win_announcement.wav" 
    
    if winner in ['X', 'O']:
        winner_name = player_names[winner]
        text_to_speak = f"Congratulations! The winner is {winner_name}."
        lang = 'en'
    elif winner == 'Draw':
        text_to_speak = "It's a draw. Game over."
        lang = 'en'
    else:
        return

    try:
        tts = gTTS(text=text_to_speak, lang=lang)
        tts.save(temp_file) 
        wave_obj = sa.WaveObject.from_wave_file(temp_file)
        play_obj = wave_obj.play()
        play_obj.wait_done() 
        os.remove(temp_file)
        
    except Exception as e:
        messagebox.showwarning("Speech Error", f"Could not play speech. Check internet and simpleaudio install. Error: {e}")

def load_images():
    global x_photo, o_photo, empty_photo
    try:
        x_img = Image.open("X_icon.png").resize((80, 80), Image.LANCZOS)
        o_img = Image.open("O_icon.png").resize((80, 80), Image.LANCZOS)
        x_photo = ImageTk.PhotoImage(x_img)
        o_photo = ImageTk.PhotoImage(o_img)
        empty_photo = tk.PhotoImage() 
    except FileNotFoundError:
        messagebox.showerror("File Error", "Image files (X_icon.png or O_icon.png) not found.")
        root.destroy() 

def check_win():
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), 
        (0, 3, 6), (1, 4, 7), (2, 5, 8), 
        (0, 4, 8), (2, 4, 6)             
    ]
    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]
    if "" not in board:
        return "Draw"
    return None

def update_info_display(symbol):
    info_label.config(text=f"Current Turn: {player_names[symbol]} ({symbol})")

def button_click(index):
    global current_player_symbol, board
    
    if board[index] == "":
        board[index] = current_player_symbol
        
        icon_to_use = x_photo if current_player_symbol == 'X' else o_photo
        buttons[index].config(image=icon_to_use, state=tk.DISABLED)
        
        winner = check_win()
        if winner:
            play_winner_sound(winner)
            
            if winner == "Draw":
                messagebox.showinfo("Game Over", "It's a Draw! No winner.")
            else:
                winner_name = player_names[winner]
                messagebox.showinfo("Game Over", f"Congratulations! The winner is: {winner_name} ({winner})!")
            reset_game()
            return

        current_player_symbol = 'O' if current_player_symbol == 'X' else 'X'
        update_info_display(current_player_symbol)

def reset_game():
    global current_player_symbol, board
    current_player_symbol = 'X'
    board = [""] * 9
    
    for i in range(9):
        buttons[i].config(image=empty_photo, state=tk.NORMAL)
    
    update_info_display(current_player_symbol)
    root.withdraw() 
get_player_names() 
root.deiconify() 

root.title("Tic-Tac-Toe Multimedia Game")
root.config(padx=10, pady=10, bg="#212121") 

load_images()

names_label = tk.Label(
    root,
    text=f"X: {player_names['X']}  |  O: {player_names['O']}",
    font=("Arial", 12),
    fg="#00E676", 
    bg="#212121",
    pady=5
)
names_label.grid(row=0, column=0, columnspan=3)

info_label = tk.Label(
    root, 
    font=("Arial", 16, "bold"),
    fg="white", 
    bg="#212121",
    pady=10
)
info_label.grid(row=1, column=0, columnspan=3) 
update_info_display(current_player_symbol) 

for i in range(9):
    button = tk.Button(
        root,
        image=empty_photo, 
        width=100, 
        height=100,
        bg="#424242", 
        activebackground="#616161",
        bd=0, 
        command=lambda i=i: button_click(i)
    )
    row_num = (i // 3) + 2 
    col_num = i % 3
    button.grid(row=row_num, column=col_num, padx=3, pady=3)
    
    buttons.append(button)

reset_button = tk.Button(
    root,
    text="🔄 Start New Game",
    command=reset_game,
    bg="#00796b", 
    fg="white",
    font=("Arial", 10, "bold")
)
reset_button.grid(row=6, column=0, columnspan=3, pady=15) 

root.mainloop()
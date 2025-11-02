import socket
import threading
import tkinter as tk
from tkinter import messagebox

HOST = input("Server IP: ")  
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

mark = client.recv(1024).decode()
board = [" "]*9
turn = "X"

root = tk.Tk()
root.title(f"TicTacToe - You are {mark}")

buttons = []

def send_move(i):
    if turn == mark and board[i] == " ":
        client.send(str(i).encode())

def update_board(status):
    global board, turn
    b, turn, winner = status.split("|")
    board = list(b)

    for i in range(9):
        buttons[i]["text"] = board[i]

    if winner != "None":
        if winner == "Draw":
            messagebox.showinfo("Result", "Draw!")
        elif winner == mark:
            messagebox.showinfo("Result", "You WIN!")
        else:
            messagebox.showinfo("Result", "You LOSE!")
        root.quit()

def listen():
    while True:
        try:
            status = client.recv(1024).decode()
            if not status: break
            update_board(status)
        except:
            break

threading.Thread(target=listen, daemon=True).start()

frame = tk.Frame(root)
frame.pack()

for i in range(9):
    b = tk.Button(frame, text=" ", width=6, height=3, font=("Arial", 24),
                  command=lambda i=i: send_move(i))
    b.grid(row=i//3, column=i%3)
    buttons.append(b)

root.mainloop()

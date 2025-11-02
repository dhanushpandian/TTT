import socket
import threading

HOST = "0.0.0.0"
PORT = 5555

board = [" "] * 9
turn = "X"
players = {}
lock = threading.Lock()

def check_winner():
    win = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in win:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    if " " not in board:
        return "Draw"
    return None

def handle_client(conn, mark):
    global turn

    conn.send(mark.encode())

    while True:
        try:
            idx = conn.recv(1024).decode()
            if not idx: break
            idx = int(idx)

            with lock:
                if turn == mark and board[idx] == " ":
                    board[idx] = mark
                    turn = "O" if turn=="X" else "X"

                winner = check_winner()

            # broadcast
            for p in players.values():
                p.send(f"{''.join(board)}|{turn}|{winner}".encode())

            if winner:
                break

        except:
            break

    conn.close()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(2)

print("Server started... waiting for players")

symbols = ["X","O"]
for sym in symbols:
    conn, addr = server.accept()
    print(f"Player {sym} connected")
    players[sym] = conn
    threading.Thread(target=handle_client, args=(conn,sym)).start()

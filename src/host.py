import socket
import threading
import json
from RSA import encrypt, decrypt, make_keys

HOST = "127.0.0.1"
PORT = 5000

MY_PRIV, MY_PUB = make_keys()
CLIENT_PUB = None

def recv_loop(conn): # recieve from client
    while True:
        data = conn.recv(4096)
        if not data:
            print("Client has left the chat.")
            break

        c_msg = decrypt(data.decode(), MY_PRIV)
        print(f"\nClient: {c_msg}")
    conn.close()

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(1) # listen for one connection only
    print("Successfully initialized. Waiting for client...")
    conn, addr = s.accept()
    print("Connected:", addr)

    # key exchange
    conn.sendall(json.dumps(MY_PUB).encode())
    CLIENT_PUB = tuple(json.loads(conn.recv(4096).decode()))

    threading.Thread(target=recv_loop, args=(conn,), daemon=True).start() # create thread to recieve messages concurrently with the program.

    while True:
        msg = input("You: ")
        if msg.lower() == "quit":
            break

        ct = encrypt(msg, CLIENT_PUB)
        conn.sendall(ct.encode())

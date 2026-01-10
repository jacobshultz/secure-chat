import socket
import threading
import json
from RSA import encrypt, decrypt, make_keys

HOST = "127.0.0.1"
PORT = 5000

MY_PRIV, MY_PUB = make_keys()
HOST_PUB = None

def recv_loop(sock): # Receive data from host
    while True:
        data = sock.recv(4096)
        if not data:
            print("Host has left the chat.")
            break

        h_msg = decrypt(data.decode(), MY_PRIV)
        print(f"\nServer: {h_msg}")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    print("Initialized. Connecting now.")

    s.connect((HOST, PORT))

    # key exchange
    HOST_PUB = tuple(json.loads(s.recv(4096).decode()))
    s.sendall(json.dumps(MY_PUB).encode())

    threading.Thread(target=recv_loop, args=(s,), daemon=True).start()

    while True:
        msg = input("You: ")
        if msg.lower() == "quit":
            break

        ct = encrypt(msg, HOST_PUB)
        s.sendall(ct.encode())

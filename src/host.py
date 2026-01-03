import socket

HOST = "127.0.0.1"  # Standard loopback interface address (localhost)
PORT = 65432  # Port to listen on (non-privileged ports are > 1023)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: # create IPv4 TCP socket
    s.bind((HOST, PORT)) # associate this socket with the IP and port
    s.listen() # wait for connections
    conn, addr = s.accept() # blocks execution and wait for client connection
    with conn: # with the new client connection (also a socket) perform work
        print(f"Connected by {addr}")
        while True:
            data = conn.recv(1024)
            if not data: # if data is an empty bytes object the client has closed the connection.
                print("Client terminated the connection, closing...")
                break
            conn.sendall(data)
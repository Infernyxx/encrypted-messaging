import socket

HOST = "127.0.0.1"  # The server's hostname or IP address
PORT = 65432  # The port used by the server

xstr = input("Enter a string to print:")
bstr = xstr.encode("utf-8")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(bstr)
    data = s.recv(1024)

print(f"Received {data!r}")

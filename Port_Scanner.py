import socket

target = "127.0.0.1"
port = 5340

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
print("socket wurde erstellt")

client.settimeout(2)
result = client.connect((target, port))

if result is None:
    print(f"port {port} is open")
else:
    print(f"port {port} is closed")

client.close()



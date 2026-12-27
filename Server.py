import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 5340))
server.listen()

print("Listening on 127.0.0.1:5340")

connection, address = server.accept()

print(f"connection {address[0]}:{address[1]} established")

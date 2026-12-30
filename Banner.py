import socket


def banner(ip,port,message):

    client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect((ip,port))
    client.settimeout(3)

    try:
        answer = client.recv(1024)
        if answer:
            print(answer.decode())
    except socket.timeout:
                client.sendall(message)
                answer = client.recv(1024).decode()
                return answer

answers = banner("192.168.1.212",445,"message")


print(answers)
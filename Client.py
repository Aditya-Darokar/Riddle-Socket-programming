import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 8080))

print(client.recv(1024).decode(), end="")
username = input()
client.send(username.encode())

print(client.recv(1024).decode(), end="")
password = input()
client.send(password.encode())

login_msg = client.recv(1024).decode()
print(login_msg)
if "Invalid" in login_msg:
    client.close()
    exit()

while True:
    try:
        question = client.recv(1024).decode()
        if not question:
            break

        if "Game Over" in question:
            print(question)
            break

        print("\n" + question)
        answer = input("Your Answer: ")
        client.send(answer.encode())

        feedback = client.recv(1024).decode()
        print(feedback)

    except:
        break

client.close()
import socket
import random
import time

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 8080))
server.listen(1)
print("Server is waiting for client connection...")

conn, addr = server.accept()
print("Connected with:", addr)

users = {
    "ayush": "1234",
    "bhushan": "abcd",
    "aditya": "9999"
}

conn.send("Enter username: ".encode())
username = conn.recv(1024).decode()

conn.send("Enter password: ".encode())
password = conn.recv(1024).decode()

if username in users and users[username] == password:
    conn.send(f"Welcome {username}! Login successful.\n".encode())
else:
    conn.send("Invalid credentials! Connection closed.".encode())
    conn.close()
    server.close()
    exit()

riddles = [
    ("What has to be broken before you can use it?", "Egg"),
    ("What has keys but can’t open locks?", "Keyboard"),
    ("What has hands but can’t clap?", "Clock"),
    ("I’m tall when I’m young, and I’m short when I’m old. What am I?", "Candle"),
    ("What goes up but never comes down?", "Age"),
    ("The more of this there is, the less you see. What is it?", "Darkness"),
    ("What runs but never walks?", "River"),
    ("What has one eye but cannot see?", "Needle"),
    ("What can you catch but not throw?", "Cold"),
    ("What gets wetter the more it dries?", "Towel")
]

score = 0
num_riddles = 3  
selected_riddles = random.sample(riddles, num_riddles)  

for i, (question, answer) in enumerate(selected_riddles, 1):
    conn.send(f"Riddle {i}: {question}".encode())
    client_ans = conn.recv(1024).decode().strip()
    print(f"{username} answered: {client_ans}")

    if client_ans.lower() == answer.lower():
        conn.send(" Correct Answer!\n".encode())
        score += 1
    else:
        conn.send(f" Wrong! Correct answer is: {answer}\n".encode())

    time.sleep(1)


conn.send(f" Game Over! Your Final Score: {score}/{num_riddles}".encode())


conn.close()
server.close()
print(f"Game ended for {username}. Final Score: {score}/{num_riddles}")
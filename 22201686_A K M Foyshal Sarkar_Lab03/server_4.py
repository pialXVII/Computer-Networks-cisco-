import socket
import threading


SERVER_PORT = 5051
BUFFER_SIZE = 16
ENCODING = 'utf-8'
DISCONNECT_SIGNAL = "False"


server_hostname = socket.gethostname()
server_ip = socket.gethostbyname(server_hostname)

print(f"Server Hostname: {server_hostname}")
print(f"Server IP Address: {server_ip}")

server_address = (server_ip, SERVER_PORT)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(server_address)
server_socket.listen()

print(f"Server running on {server_ip}:{SERVER_PORT}")

def calculate_salary(hours):
    try:
        hours = float(hours)
    except ValueError:
        return "Invalid input. Please enter a numeric value."

    if hours <= 40:
        salary = hours * 200
    else:
        salary = 8000 + (hours - 40) * 300
    return f"Salary: Tk {salary:.2f}"

def handle_client(connection, client_address):
    print(f"Connection established with client: {client_address}")
    connected = True
    while connected:
        raw_msg_length = connection.recv(BUFFER_SIZE).decode(ENCODING)
        print(f"Raw message length from the client: {raw_msg_length}")
        if raw_msg_length:
            msg_length = int(raw_msg_length.strip())
            message = connection.recv(msg_length).decode(ENCODING)

            if message == DISCONNECT_SIGNAL:
                connection.send("Goodbye!".encode(ENCODING))
                print("Client requested disconnect. Closing connection.")
                connected = False
            else:
                reply = calculate_salary(message)
                print(f"Received hours: {message} | {reply}")
                connection.send(reply.encode(ENCODING))
        else:
            connected = False
    connection.close()
    print("Closed connection with client.\n")

while True:
    connection, client_address = server_socket.accept()
    thread = threading.Thread(target=handle_client, args=(connection, client_address))
    thread.start()
    print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import socket
import threading

# Initialize server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 12345))
server_socket.listen(5)

# Generate RSA key pair
server_key = RSA.generate(2048)

# List of connected clients
clients = []

# Function to encrypt message
def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
    return cipher.iv + ciphertext

# Function to decrypt message
def decrypt_message(key, encrypted_message):
    iv = encrypted_message[:AES.block_size]
    ciphertext = encrypted_message[AES.block_size:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_message = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return decrypted_message.decode()

# TCP is a byte stream, so each chat message is prefixed with its length
def send_data(sock, data):
    sock.sendall(len(data).to_bytes(4, 'big') + data)

def recv_exact(sock, size):
    data = b''
    while len(data) < size:
        chunk = sock.recv(size - len(data))
        if not chunk:
            raise ConnectionError("Connection closed")
        data += chunk
    return data

def recv_data(sock):
    size = int.from_bytes(recv_exact(sock, 4), 'big')
    return recv_exact(sock, size)

# Function to handle client connection
def handle_client(client_socket, client_address):
    print(f"Connected with {client_address}")
    entry = None
    try:
        # Send server's public key to client
        client_socket.send(server_key.publickey().export_key(format='PEM'))

        # Receive client's public key
        client_received_key = RSA.import_key(client_socket.recv(2048))

        # Generate AES key for message encryption
        aes_key = get_random_bytes(16)

        # Encrypt the AES key using the client's public key
        cipher_rsa = PKCS1_OAEP.new(client_received_key)
        encrypted_aes_key = cipher_rsa.encrypt(aes_key)
        client_socket.send(encrypted_aes_key)

        # Add client to the list
        entry = (client_socket, aes_key)
        clients.append(entry)

        while True:
            encrypted_message = recv_data(client_socket)
            decrypted_message = decrypt_message(aes_key, encrypted_message)
            print(f"Received from {client_address}: {decrypted_message}")

            if decrypted_message == "exit":
                break

            # Send received message to all other clients
            for client, key in list(clients):
                if client != client_socket:
                    try:
                        send_data(client, encrypt_message(key, decrypted_message))
                    except OSError:
                        pass  # that client's own thread will clean it up
    except (OSError, ValueError) as error:
        print(f"Error with {client_address}: {error}")
    finally:
        if entry in clients:
            clients.remove(entry)
        client_socket.close()
        print(f"Connection with {client_address} closed")

# Accept and handle client connections
while True:
    client_socket, client_address = server_socket.accept()
    client_thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
    client_thread.start()

import socket

def whois_lookup(domain: str): # passing a string variable called domain
    s = socket.socket(socket.AF_INET, # socket method takes 2 inputs, socket 1, socket 2. AF_INET = address family internet
    socket.SOCK_STREAM) # Declares we want a tcp socket type
    s.connect(("whois.iana.org", 43))
    s.send(f"{domain}\r\n".encode())
    response = s.recv(4096).decode()
    s.close()
    return response

print(whois_lookup("google.com"))
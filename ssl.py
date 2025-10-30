import socket, ssl
context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
context.load_cert_chain(certfile="server.crt", keyfile="server.key")
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('localhost', 8443))
s.listen(1)
conn, addr = s.accept()
ssl_conn = context.wrap_socket(conn, server_side=True)
print(ssl_conn.recv(1024))
ssl_conn.send(b"SSL Secure!")
#openssl s_client -connect localhost:8443
#openssl req -x509 -newkey rsa:2048 -keyout server.key -out server.crt  -nodes

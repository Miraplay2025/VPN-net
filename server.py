import socket
import threading
import select
import os

def handle_client(connection):
    try:
        # Recebe a saudação inicial do protocolo SOCKS5
        data = connection.recv(262)
        if not data: return
        # Responde que não exige autenticação
        connection.sendall(b"\x05\x00")
        
        data = connection.recv(4)
        if not data: return
        
        mode = data[1]
        addr_type = data[3]
        
        if addr_type == 1: # IPv4
            addr = socket.inet_ntoa(connection.recv(4))
        elif addr_type == 3: # Domain name
            addr_len = connection.recv(1)[0]
            addr = connection.recv(addr_len).decode()
        
        port = int.from_bytes(connection.recv(2), 'big')
        
        # Conecta ao destino
        remote = socket.create_connection((addr, port), timeout=10)
        connection.sendall(b"\x05\x00\x00\x01\x00\x00\x00\x00\x00\x00")
        
        # Faz o túnel de dados
        def forward(src, dst):
            try:
                while True:
                    r, w, e = select.select([src], [], [], 20)
                    if not r: break
                    data = src.recv(8192)
                    if not data: break
                    dst.sendall(data)
            except: pass

        t1 = threading.Thread(target=forward, args=(connection, remote))
        t2 = threading.Thread(target=forward, args=(remote, connection))
        t1.start()
        t2.start()
    except:
        pass

def main():
    PORT = int(os.environ.get("PORT", 10000))
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", PORT))
    server.listen(100)
    print(f"SOCKS5 Proxy ON - Porta {PORT}")
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn,), daemon=True).start()

if __name__ == "__main__":
    main()

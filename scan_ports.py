import socket

def scan_port(host, port, timeout=1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    result = s.connect_ex((host, port))
    s.close()
    return result == 0

def main():
    host = "192.168.56.102"
    ports = [21, 22, 23, 53, 80, 443, 3306, 8080]
    print(f"Escaneando {host}...")
    for port in ports:
        if scan_port(host, port):
            print(f"Puerto {port}: ABIERTO")
        else:
            print(f"Puerto {port}: cerrado")

if __name__ == "__main__":
    main()

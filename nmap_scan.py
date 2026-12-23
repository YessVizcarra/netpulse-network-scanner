import os
import subprocess

def nmap_sv(host: str) -> str:
    command = ["nmap", "-sV", host]
    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout

def main() -> None:
    host = "192.168.56.102"
    output = nmap_sv(host)
    print(output)

    print("HOST            PUERTO   SERVICIO  VERSION")
    for line in output.splitlines():
        if "/tcp" in line and "open" in line:
            parts = line.split()
            print(f"{host}  {parts[0]}  {parts[2]}      {' '.join(parts[3:])}")

    os.makedirs("examples", exist_ok=True)
    with open("examples/nmap_sv_192.168.56.102.txt", "w") as f:
        f.write(output)

if __name__ == "__main__":
    main()

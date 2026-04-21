import socket
import json
from datetime import datetime
from scanner.services import COMMON_PORTS

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except Exception:
        return False

def get_service_name(port):
    return COMMON_PORTS.get(port, "Unknown Service")

def scan_target(target, start_port, end_port):
    open_ports = []

    print(f"\nScanning target: {target}")
    print(f"Port range: {start_port}-{end_port}")
    print("-" * 40)

    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            service = get_service_name(port)
            print(f"[OPEN] Port {port} - {service}")
            open_ports.append({
                "port": port,
                "service": service
            })

    if not open_ports:
        print("No open ports found in this range.")

    return open_ports

def save_results(target, open_ports):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"results/scan_{target.replace('.', '_')}_{timestamp}.json"

    data = {
        "target": target,
        "timestamp": timestamp,
        "open_ports": open_ports
    }

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(f"\nResults saved to: {filename}")

def main():
    print("Simple Network Scanner")
    print("=" * 40)

    target = input("Enter target IP address (example 127.0.0.1): ").strip()
    start_port = int(input("Enter start port: ").strip())
    end_port = int(input("Enter end port: ").strip())

    open_ports = scan_target(target, start_port, end_port)
    save_results(target, open_ports)

if __name__ == "__main__":
    main()
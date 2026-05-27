

import socket

# Target host
target = input("Enter Target IP or Website: ")

# Common ports to scan
ports = [20, 21, 22, 23, 25, 53, 80, 110, 443]

print(f"\nScanning Target: {target}\n")

# Output file
output_file = open("output.txt", "w")

for port in ports:

    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    scanner.settimeout(1)

    result = scanner.connect_ex((target, port))

    if result == 0:
        output = f"Port {port} is OPEN"
        print(output)
        output_file.write(output + "\n")

    else:
        output = f"Port {port} is CLOSED"
        print(output)
        output_file.write(output + "\n")

    scanner.close()

output_file.close()

print("\nScanning Completed.")
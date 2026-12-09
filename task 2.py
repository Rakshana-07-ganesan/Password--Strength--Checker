import socket

print("===================================")
print("       PORT STATUS CHECKER")
print("===================================")

host = input("Enter host (127.0.0.1): ")


port_input = input("Enter port or range (example: 8000 or 20-25): ")

try:
    
    socket.gethostbyname(host)

    
    if "-" in port_input:
        start, end = map(int, port_input.split("-"))
    else:
        start = end = int(port_input)

    
    if start < 1 or end > 65535 or start > end:
        print("Invalid port range.")
        raise SystemExit

    
    if end - start + 1 > 100:
        print("Error: Maximum 100 ports can be checked.")
        raise SystemExit

    print("\nScanning", host, "...\n")

    
    for port in range(start, end + 1):

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.settimeout(1)

        result = s.connect_ex((host, port))

        if result == 0:
            print("Port", port, ": Open")
        else:
            print("Port", port, ": Closed")

        s.close()

except socket.gaierror:
    print("Error: Hostname could not be resolved.")

except ValueError:
    print("Error: Enter a valid port number or range.")

except KeyboardInterrupt:
    print("\nScanning stopped by user.")

print("\nScan completed.")
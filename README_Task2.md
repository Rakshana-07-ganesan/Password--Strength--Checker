# Task 2: Port Status Checker

## Project Overview

The Port Status Checker is a Python-based networking tool developed as part of my Cyber Security Internship at Virtual Works.

This tool checks whether a TCP port on a specified host is Open or Closed using Python's built-in Socket module.

## Objectives

- Understand TCP port communication.
- Learn basic network scanning concepts.
- Identify open and closed ports.
- Understand the role of commonly used network ports.

## Features

- Checks the status of a single TCP port.
- Supports scanning a range of ports.
- Uses a 1-second connection timeout.
- Handles invalid hostnames.
- Restricts scanning to a maximum of 100 ports.
- Displays clear Open or Closed status messages.

## Technologies Used

- Python 3
- Socket Module
- PowerShell

## How It Works

1. The user enters a hostname or IP address.
2. The user enters a port number or a range of ports.
3. The program creates a TCP socket.
4. It uses `connect_ex()` to check the connection.
5. If the return value is `0`, the port is displayed as Open.
6. Otherwise, the port is displayed as Closed.

## How to Run

**Step 1:** Install Python 3.

**Step 2:** Download or clone this repository.

**Step 3:** Open PowerShell in the project folder.

**Step 4:** Run the following command:

```bash
python "task 2.py"
```

**Step 5:** Enter the host and port number when prompted.

## Sample Outputs

### 1. Open Port

```text
Enter host: 127.0.0.1
Enter port: 8000

Port 8000 : Open
```

### 2. Closed Port

```text
Enter host: 127.0.0.1
Enter port: 8000

Port 8000 : Closed
```

### 3. Port Range Checking

```text
Enter host: 127.0.0.1
Enter port: 20-25

Port 20 : Closed
Port 21 : Closed
Port 22 : Closed
Port 23 : Closed
Port 24 : Closed
Port 25 : Closed
```

### 4. Invalid Hostname

```text
Error: Hostname could not be resolved.
```

## Commonly Used Port Numbers

| Port Number | Service | Purpose |
|---|---|---|
| 22 | SSH | Secure remote access |
| 80 | HTTP | Web communication |
| 443 | HTTPS | Secure web communication |

## Testing

The program was tested using:

- Localhost (`127.0.0.1`).
- A local Python web server on port 8000.
- Open and closed port conditions.
- Invalid hostname input.
- Port range checking (20–25).

## Security Notice

This tool must only be used on systems you own or have explicit permission to test.

For practice, use localhost (`127.0.0.1`) or the Nmap project's authorized practice host, following its usage guidelines.

## Learning Outcomes

- Gained practical experience with Python socket programming.
- Understood TCP connections and port status.
- Learned basic network troubleshooting.
- Improved knowledge of network security fundamentals.

## Author

**Rakshana G**

Cyber Security Intern – Virtual Works

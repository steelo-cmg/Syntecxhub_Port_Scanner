import socket
from datetime import datetime


def scan_range():
    while True:
        try:

            server = input("Enter a remote host to scan: ")
            server_ip = socket.gethostbyname(server)
            start_port = int(input("What point would you like the scan to \
start from? (Enter a number): "))
            end_port = int(input("Please enter the endpoint of your port scan \
(Enter a number): "))
            start_time = datetime.now()
            for port in range(start_port, end_port + 1):
                sock = socket.socket()
                result = sock.connect_ex((server_ip, port))
                if result == 0:
                    print(f" Port {port} is open ")
                sock.close()
            end_time = datetime.now()
            total_time = end_time - start_time
            print(f"\n Scan completed in {total_time}")
            break
        
        except ValueError:
            print("Please enter a valid number.")

        except socket.gaierror:
            print("Hostname could not be resolved.")


def scan_port():
    while True:
        try:
            server = input("Enter a remote host to scan: ")
            serverIP = socket.gethostbyname(server)

            port = int(input("Enter the port number: "))

            start_time = datetime.now()

            sock = socket.socket()
            result = sock.connect_ex((serverIP, port))
            sock.close()

            end_time = datetime.now()
            total_time = end_time - start_time

            if result == 0:
                print(f"Port {port} is open")
            else:
                print(f"Port {port} is closed")

            print(f"Scan completed in {total_time}")

            break

        except ValueError:
            print("Please enter a valid port number.")

        except socket.gaierror:
            print("Hostname could not be resolved.")


def menu():
    while True:
        print("\n" + "=" * 40)
        print("        TCP PORT SCANNER")
        print("=" * 40)
        print("1. Scan a single port")
        print("2. Scan a range of ports")
        print("0. Exit")
        print("=" * 40)

        choice = input("Select an option: ")

        if choice == "1":
            scan_port()

        elif choice == "2":
            scan_range()

        elif choice == "0":
            print("Exiting Port Scanner...")
            break

        else:
            print("Invalid option. Please try again.")


menu()


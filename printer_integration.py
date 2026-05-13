import socket

def print_to_elgin_i9(ip_address="192.168.10.200", port=9100):
    """
    Sends a test print command to an Elgin i9 printer over Ethernet.
    """
    try:
        # Create a TCP/IP socket
        print(f"Connecting to printer at {ip_address}:{port}...")
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Set a timeout so we don't hang indefinitely if the printer is offline
        s.settimeout(5.0)

        s.connect((ip_address, port))

        # Initialize printer (ESC @)
        s.sendall(b'\x1b\x40')

        # Write some text
        text = "Hello! Elgin i9 Printer Integration Successful.\n"
        s.sendall(text.encode('utf-8'))

        # Feed lines
        s.sendall(b'\n\n\n\n')

        # Cut paper (GS V 0)
        s.sendall(b'\x1d\x56\x00')

        print("Print command sent successfully.")

    except socket.timeout:
        print(f"Connection to {ip_address}:{port} timed out. Ensure the printer is on and reachable.")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        try:
            s.close()
        except:
            pass

if __name__ == "__main__":
    print_to_elgin_i9()

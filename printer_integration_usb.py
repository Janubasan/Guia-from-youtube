import platform
import os
import sys

def print_to_elgin_i9_usb():
    """
    Sends a test print command to an Elgin i9 printer over USB.
    """
    system = platform.system()
    print(f"Detected OS: {system}")

    if system == "Windows":
        # On Windows, USB printers are often mapped to LPT ports or COM ports,
        # or can be written to directly via their UNC share name if shared.
        # Alternatively, pyserial can be used if a virtual COM port driver is installed.
        #
        # For a direct USB Raw print on Windows without special drivers,
        # writing to the printer spooler using win32print is standard, but requires pywin32.
        #
        # Here is a simpler approach assuming the printer is mapped to COM1 or LPT1
        # or if the user provides the correct device path.

        # Example device paths depending on driver:
        # 'COM1', 'LPT1', or '\\\\.\\Elgin_i9'
        usb_port = 'COM1'  # Change this to match the actual COM port the printer is installed on

        try:
            import serial
            print(f"Attempting to connect to printer on {usb_port} using PySerial...")
            with serial.Serial(usb_port, 9600, timeout=1) as ser:

                # Initialize printer (ESC @)
                ser.write(b'\x1b\x40')

                # Write some text
                text = "Hello! Elgin i9 USB Printer Integration Successful.\n"
                ser.write(text.encode('utf-8'))

                # Feed lines
                ser.write(b'\n\n\n\n')

                # Cut paper (GS V 0)
                ser.write(b'\x1d\x56\x00')

            print("Print command sent successfully via USB/COM port.")

        except ImportError:
            print("Error: 'pyserial' module is required on Windows. Install it with: pip install pyserial")
        except Exception as e:
            print(f"An error occurred: {e}")
            print(f"Make sure the Elgin i9 is connected, turned on, and mapped to {usb_port}.")

    else:
        # On Linux/macOS, USB printers often show up as /dev/usb/lp0 or similar
        usb_port = '/dev/usb/lp0'

        print(f"Attempting to write directly to {usb_port}...")
        try:
            with open(usb_port, 'wb') as ser:
                # Initialize printer (ESC @)
                ser.write(b'\x1b\x40')

                # Write some text
                text = "Hello! Elgin i9 USB Printer Integration Successful.\n"
                ser.write(text.encode('utf-8'))

                # Feed lines
                ser.write(b'\n\n\n\n')

                # Cut paper (GS V 0)
                ser.write(b'\x1d\x56\x00')

            print("Print command sent successfully via USB device file.")
        except PermissionError:
            print(f"Permission denied to write to {usb_port}. Try running with sudo or adding your user to the 'lp' group.")
        except FileNotFoundError:
            print(f"Device {usb_port} not found. Ensure the printer is connected and turned on.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    print_to_elgin_i9_usb()

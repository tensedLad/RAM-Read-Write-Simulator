"""
RAM Read/Write Simulator
Computer Organization Mini Project

Models an 8-location RAM with 8 bits per location.
Addresses: 0-7 (binary: 000-111)
"""

MEMORY_SIZE = 8
DATA_WIDTH = 8

# Each memory location initially contains 00000000.
memory = ["0" * DATA_WIDTH for _ in range(MEMORY_SIZE)]


def get_valid_address():
    """Read and validate a decimal memory address from 0 to 7."""
    try:
        address = int(input("Enter memory address (0-7): ").strip())
    except ValueError:
        print("Error: Please enter a valid integer.")
        return None

    if not 0 <= address < MEMORY_SIZE:
        print("Error: Address must be between 0 and 7.")
        return None

    return address


def write_memory():
    """Store an 8-bit binary value at the selected address."""
    address = get_valid_address()
    if address is None:
        return

    data = input("Enter 8-bit binary data: ").strip()

    if len(data) != DATA_WIDTH or any(bit not in "01" for bit in data):
        print("Error: Data must contain exactly 8 binary digits (0 or 1).")
        return

    memory[address] = data
    print(f"Data {data} written successfully at address {address} "
          f"({address:03b}).")


def read_memory():
    """Display the value stored at the selected address."""
    address = get_valid_address()
    if address is None:
        return

    print(f"Data at address {address} ({address:03b}): {memory[address]}")


def display_memory():
    """Display all eight memory locations and their contents."""
    print("\n" + "=" * 38)
    print("             RAM CONTENTS")
    print("=" * 38)
    print(f"{'Decimal':<12}{'Binary':<12}{'Stored Data'}")
    print("-" * 38)

    for address, data in enumerate(memory):
        print(f"{address:<12}{address:03b}{'':<9}{data}")

    print("=" * 38)


def main():
    """Run the menu until the user chooses Exit."""
    while True:
        print("\n===== RAM READ/WRITE SIMULATOR =====")
        print("1. Write Data")
        print("2. Read Data")
        print("3. Display Memory")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            write_memory()
        elif choice == "2":
            read_memory()
        elif choice == "3":
            display_memory()
        elif choice == "4":
            print("Program terminated.")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()

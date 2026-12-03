# RAM Read/Write Simulator

A Python-based model of an 8-location RAM for a Computer Organization mini project.

## Project specifications

- **Memory capacity:** 8 locations × 8 bits
- **Address range:** Decimal 0–7 (binary 000–111)
- **Data width:** 8 bits per location
- **Initial value:** `00000000` in every location
- **Operations:** Write, Read, Display Memory, Exit
- **Input validation:** Rejects invalid addresses and data that is not exactly 8 binary digits

## Requirements

- Python 3.x
- Any operating system with Python installed (Windows, Linux, or macOS)

No external Python packages are required.

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python ram_simulator.py
   ```

   On some systems, use:

   ```bash
   python3 ram_simulator.py
   ```

## Example

1. Select `1. Write Data`.
2. Enter address `2`.
3. Enter data `10101010`.
4. Select `2. Read Data` and enter address `2`.

The program should display:

```text
Data at address 2 (010): 10101010
```

Select `3. Display Memory` to see all eight locations.

## Important note

This is a software simulation of RAM's logical read/write behaviour. Data is held in the program's memory and resets to `00000000` when the program is restarted. It does not simulate physical RAM circuitry or hardware access timing.

## Author

- Name: Shahid Afridi
- University Roll No.: 27600125012
- Department: Computer Science & Engineering
- Institute: Budge Budge Institute of Technology (BBIT)
- Subject: Computer Organization

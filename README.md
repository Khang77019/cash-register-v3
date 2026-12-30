# Cash Register v3

A command-line cashier program written in Python. It is the same program as the previous version, but the code is split into small functions.

## Features

- Reads several items for one customer until the user types `xong`
- Keeps the distinct item names in a set (case-insensitive)
- Adds up the total with `line_total`
- Asks for the money given until it is enough, then shows the change

## Input rules

- Item name: not empty
- Unit price: whole number from 1 to 10.000.000
- Quantity: whole number from 1 to 1000
- Money given: whole number from 0 to 1.000.000.000.000
- Invalid input is rejected and the program asks again

## Functions

| Function | Returns |
|---|---|
| `is_whole_number(text, low, high)` | `True` or `False` |
| `ask_whole_number(message, low, high)` | a whole number |
| `line_total(price, quantity)` | the total of one line |
| `read_items()` | number of lines, total, set of item names |
| `take_payment(total)` | the amount given |
| `main()` | prints the invoice |

## How to run

Requires Python 3. No external libraries are needed.

On Windows (PowerShell), open a terminal in this folder and run:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
python main.py
```

## Test cases

| # | Input | Expected result |
|---|---|---|
| 1 | `Sua 15000 3`, `Xuc xich 8500 12`, `sua 15000 1`, `xong`, pay `100000` then `200000` | 3 lines, 2 distinct items, total 162000, short 62000, change 38000 |
| 2 | `Ao 100000 1`, `xong`, pay `100000` | total 100000, no change |
| 3 | `xong` immediately | "Không có món nào" |
| 4 | `Ao`, price `abc` then `0` then `25000`, quantity `2`, `xong`, pay `53500` | asks again twice, total 50000, change 3500 |

## Development notes

Written by me as a practice exercise. Each function is tested with `assert` before the main program is written.
# Cinema Booking

A terminal-based cinema booking simulator with 48 seats per screening and tickets priced at Rs. 150 each.

## Run

```sh
python3 main.py
```

Choose a date within the next seven days and a show at 10 AM, 1 PM, 4 PM or 7 PM. Enter seats such as `A1 A2` to book, and keep the booking ID for cancellation. Each screening has its own JSON reservation file.

`booking.py` handles reservations and storage; `main.py` handles the menu. Keep both files together. Run one copy at a time. No real payments are processed.

Python 3 standard library only. Developed with AI assistance.

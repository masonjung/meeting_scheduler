
<img width="333" height="333" alt="image" src="https://github.com/user-attachments/assets/e87c99bf-9532-46d4-868c-887d577087ef" />

# Meeting Scheduler

A Python package for finding available meeting slots based on participant schedules.

## Features

- Find the first available meeting slot of a specified duration
- Find all available meeting slots within working hours
- Configurable working hours and lunch breaks
- Handles overlapping schedules and merges busy periods
- Robust parsing of time formats
- Comprehensive error handling

## Installation

Clone this repository and install locally:

```bash
git clone https://github.com/masonjung/meeting_scheduler
cd meeting-scheduler
pip install -e .
```

Or install requirements if any dependencies are added:

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from scheduler import MeetingScheduler

# Define participant schedules
schedule = {
    "alice": ["09:00–10:00", "14:00–15:00"],
    "bob": ["10:30–11:30", "15:30–16:30"],
    "charlie": ["09:30–10:30", "13:00–14:00"]
}

# Create scheduler
scheduler = MeetingScheduler(schedule)

# Find first available 60-minute slot
meeting_time = scheduler.find_meeting_time(60)
print(f"Available slot: {meeting_time}")

# Find all available 30-minute slots
all_slots = scheduler.find_all_slots(30)
print(f"All available slots: {all_slots}")
```

## API Reference

### `MeetingScheduler(schedule, day_start="09:00", day_end="18:00", lunch=("12:00", "13:00"))`

Creates a new meeting scheduler instance.

**Parameters:**
- `schedule` (dict): Dictionary mapping participant names to lists of busy time slots
- `day_start` (str): Start of working day in "HH:MM" format (default: "09:00")
- `day_end` (str): End of working day in "HH:MM" format (default: "18:00")  
- `lunch` (tuple): Lunch break as (start, end) tuple in "HH:MM" format (default: ("12:00", "13:00"))

### `find_meeting_time(duration_minutes)`

Finds the first available meeting slot of the specified duration.

**Parameters:**
- `duration_minutes` (int): Duration of the meeting in minutes

**Returns:**
- `str`: First available time slot in "HH:MM–HH:MM" format, or `None` if no slot is found

### `find_all_slots(duration_minutes)`

Finds all available meeting slots of the specified duration.

**Parameters:**
- `duration_minutes` (int): Duration of the meeting in minutes

**Returns:**
- `list`: List of available time slots in "HH:MM–HH:MM" format

## Time Format

Time slots should be provided in "HH:MM–HH:MM" format using the en-dash (–) character. For example:
- "09:00–10:00" (9:00 AM to 10:00 AM)
- "14:30–15:30" (2:30 PM to 3:30 PM)

## Examples

See the `examples/` directory for more detailed usage examples:

```bash
python examples/demo.py
```

## Testing

Run the test suite:

```bash
python -m pytest tests/
```

Or run with unittest:

```bash
python -m unittest tests.test_scheduler
```

## Project Structure

```
meeting-scheduler/
│
├── scheduler/                # Main source code package
│   ├── __init__.py
│   └── scheduler.py          # MeetingScheduler class
│
├── tests/                    # Unit tests
│   └── test_scheduler.py
│
├── examples/                 # Example scripts
│   └── demo.py
│
├── README.md                 # This file
├── requirements.txt          # Dependencies
├── .gitignore               # Git ignore rules
└── LICENSE                  # License file
```

## Algorithm

The scheduler works by:

1. **Parsing**: Converting time strings to minutes from midnight for easier calculation
2. **Merging**: Combining overlapping busy periods to create a consolidated schedule
3. **Gap Finding**: Identifying available time slots between busy periods
4. **Validation**: Ensuring meeting duration fits within working hours and available gaps

The algorithm efficiently handles:
- Overlapping schedules between participants
- Invalid or malformed time entries
- Edge cases like zero-duration meetings or meetings longer than the work day
- Custom working hours and lunch breaks

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Commit your changes (`git commit -am 'Add new feature'`)
7. Push to the branch (`git push origin feature/new-feature`)
8. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

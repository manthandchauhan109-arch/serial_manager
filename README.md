# Serial Manager

A simple Python OOP CLI program using a `Serial` class to enter and display TV/web serial details (code, title, episode duration, and number of episodes).

## Features

- Default values for `duration` (`30.0 mins`) and `no_of_episodes` (`10`).
- Two interactive input modes:
  - **Option 1:** Enter only `serial_code` and `title` (keeps default duration and episode count).
  - **Option 2:** Enter `serial_code`, `title`, `duration`, and `no_of_episodes`.
- Basic validation for invalid numbers, negative values, and menu choices.

## Project Structure

```text
serial_manager/
├── serial_manager.py   # Serial class and CLI entrypoint
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher (no external packages required)

### Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/serial_manager.git
   cd serial_manager
   ```

2. Run the program:
   ```bash
   python serial_manager.py
   ```

### Example Output (Option 1)

```text
Enter 1 for new serial, 2 for new serial with duration and episodes: 1
Enter serial code: 101
Enter title: Demo Show
Your serial code: 101
Your title: Demo Show
Your duration: 30.0 mins
Your number of episodes: 10
```

## Cleanups Applied

- Fixed prompt typo `"ënter duration"` → `"Enter duration (mins): "` and cleaned up prompt formatting.
- Standardized class, method, and attribute names to PEP 8 (`Serial`, `new_serial`, `other_entries`, `serial_code`, `no_of_episodes`).
- Added `try/except ValueError` validation for numeric inputs, negative values, and menu choices.

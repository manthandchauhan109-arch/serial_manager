class Serial:
    def __init__(self):
        self.serial_code = 0
        self.title = ""
        self.duration = 30.0
        self.no_of_episodes = 10

    def new_serial(self):
        self.serial_code = int(input("Enter serial code: "))
        self.title = input("Enter title: ").strip()

    def other_entries(self):
        self.duration = float(input("Enter duration (mins): "))
        self.no_of_episodes = int(input("Enter number of episodes: "))
        if self.duration < 0 or self.no_of_episodes < 0:
            raise ValueError("Duration and number of episodes cannot be negative.")

    def display(self):
        print(f"Your serial code: {self.serial_code}")
        print(f"Your title: {self.title}")
        print(f"Your duration: {self.duration} mins")
        print(f"Your number of episodes: {self.no_of_episodes}")


if __name__ == "__main__":
    my_serial = Serial()

    try:
        ans = int(
            input("Enter 1 for new serial, 2 for new serial with duration and episodes: ")
        )
        if ans == 1:
            my_serial.new_serial()
            my_serial.display()
        elif ans == 2:
            my_serial.new_serial()
            my_serial.other_entries()
            my_serial.display()
        else:
            print("Invalid choice. Please enter 1 or 2.")
    except ValueError as err:
        print(f"Invalid input: {err}")

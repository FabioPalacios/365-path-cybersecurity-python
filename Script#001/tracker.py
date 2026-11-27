from datetime import datetime
import time


def register_activity():

    activity = input("\nActivity name: ")

    if not activity.strip():
        print("Error: Activity name cannot be empty.")
        return

    print(f"\nStarting activity: {activity}")
    print("Press ENTER when you finish.")

    start_time = datetime.now()
    start_counter = time.perf_counter()

    input()

    end_time = datetime.now()
    end_counter = time.perf_counter()

    duration = end_counter - start_counter

    minutes = duration / 60

    print("\n--- Activity Summary ---")
    print(f"Activity: {activity}")
    print(f"Start: {start_time.strftime('%H:%M:%S')}")
    print(f"End: {end_time.strftime('%H:%M:%S')}")
    print(f"Duration: {minutes:.2f} minutes")


def main():

    while True:

        print("\n===== PERSONAL TRACKER =====")
        print("1. Register activity")
        print("2. Exit")

        option = input("\nSelect an option: ")

        if option == "1":
            register_activity()

        elif option == "2":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid option. Try again.")


if __name__ == "__main__":
    main()
from smart_parking import (
    greedy_parking_allocation,
    parking_fee_dp,
    solve_parking_slot_backtracking
)


# ============================================================
# GREEDY DEMONSTRATION
# ============================================================

def greedy_demo():

    print()
    print("=" * 65)
    print("PHASE 4 - GREEDY PARKING ALLOCATION")
    print("=" * 65)

    vehicle_count = int(
        input("Enter number of waiting vehicles: ")
    )

    waiting_records = []

    for i in range(vehicle_count):

        vehicle_number = input(
            "Enter vehicle number " + str(i + 1) + ": "
        )

        waiting_records.append({
            "vehicle_number": vehicle_number
        })

    slot_count = int(
        input("Enter number of available slots: ")
    )

    available_slots = []

    for i in range(slot_count):

        slot = input(
            "Enter slot " + str(i + 1) + ": "
        )

        available_slots.append(slot)

    result = greedy_parking_allocation(
        waiting_records,
        available_slots
    )

    print()
    print("GREEDY ALLOCATION RESULT")
    print("-" * 65)

    if result:

        for item in result:

            print(
                item["vehicle_number"],
                "->",
                item["assigned_slot"]
            )

    else:

        print("No vehicles could be assigned.")

    print()
    print("Greedy strategy: assign the first available")
    print("slot to the next waiting vehicle.")


# ============================================================
# DYNAMIC PROGRAMMING DEMONSTRATION
# ============================================================

def dynamic_programming_demo():

    print()
    print("=" * 65)
    print("PHASE 4 - DYNAMIC PROGRAMMING")
    print("=" * 65)

    duration = int(
        input("Enter parking duration in minutes: ")
    )

    result = parking_fee_dp(duration)

    print()
    print("DYNAMIC PROGRAMMING RESULT")
    print("-" * 65)

    print("Parking duration:", duration, "minutes")
    print("Calculated fee: Rs.", result)

    print()
    print(
        "The parking fee problem is handled using "
        "the Phase 4 DP function."
    )


# ============================================================
# BACKTRACKING DEMONSTRATION
# ============================================================

def backtracking_demo():

    print()
    print("=" * 65)
    print("PHASE 4 - BACKTRACKING")
    print("=" * 65)

    slot_count = int(
        input("Enter number of parking slots: ")
    )

    slot_names = []

    for i in range(slot_count):

        slot = input(
            "Enter slot " + str(i + 1) + ": "
        )

        slot_names.append(slot)

    vehicle_count = int(
        input("Enter number of vehicles: ")
    )

    vehicle_names = []

    for i in range(vehicle_count):

        vehicle = input(
            "Enter vehicle " + str(i + 1) + ": "
        )

        vehicle_names.append(vehicle)

    result = solve_parking_slot_backtracking(
        slot_names,
        vehicle_names
    )

    print()
    print("BACKTRACKING RESULT")
    print("-" * 65)

    if result:

        for slot, vehicle in result.items():

            print(
                vehicle,
                "->",
                slot
            )

    else:

        print("No valid assignment found.")

    print()
    print(
        "Backtracking tries possible assignments "
        "and returns a valid arrangement."
    )


# ============================================================
# RUN ALL PHASE 4 OPERATIONS
# ============================================================

def run_all():

    print()
    print("=" * 65)
    print("PARKFLOW - PHASE 4 COMPLETE VERIFICATION")
    print("=" * 65)

    greedy_demo()

    dynamic_programming_demo()

    backtracking_demo()

    print()
    print("=" * 65)
    print("PHASE 4 DEMONSTRATION COMPLETED")
    print("=" * 65)


# ============================================================
# MAIN MENU
# ============================================================

def main():

    while True:

        print()
        print("=" * 65)
        print("PARKFLOW - PHASE 4")
        print("=" * 65)

        print("1. Greedy Parking Allocation")
        print("2. Dynamic Programming - Parking Fee")
        print("3. Backtracking - Parking Slot Assignment")
        print("4. Run All Phase 4 Operations")
        print("5. Exit")

        choice = input(
            "Enter your choice: "
        )

        if choice == "1":

            greedy_demo()

        elif choice == "2":

            dynamic_programming_demo()

        elif choice == "3":

            backtracking_demo()

        elif choice == "4":

            run_all()

        elif choice == "5":

            print("Exiting Phase 4 demonstration.")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":

    main()
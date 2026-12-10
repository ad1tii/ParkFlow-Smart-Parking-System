from smart_parking import (
    LinkedList,
    LinkedListStack,
    LinkedListQueue,
    infix_to_postfix,
    evaluate_postfix
)


# ============================================================
# PARKFLOW - PHASE 1 TERMINAL VERIFICATION
# ============================================================


def linked_list_demo():

    print()
    print("=" * 65)
    print("PHASE 1 - LINKED LIST")
    print("=" * 65)

    vehicle_list = LinkedList()

    print()
    print("INPUT DATA")
    print("-" * 65)

    count = int(
        input("Enter number of vehicle records: ")
    )

    # --------------------------------------------------------
    # INSERT
    # --------------------------------------------------------

    print()
    print("LINKED LIST - INSERT")
    print("-" * 65)

    for i in range(count):

        print()
        print("Vehicle", i + 1)

        vehicle_number = input(
            "Enter vehicle number: "
        ).strip()

        owner_name = input(
            "Enter owner name: "
        ).strip()

        vehicle_type = input(
            "Enter vehicle type: "
        ).strip()

        parking_slot = input(
            "Enter parking slot: "
        ).strip()

        vehicle = {
            "vehicle_number": vehicle_number,
            "owner_name": owner_name,
            "vehicle_type": vehicle_type,
            "parking_slot": parking_slot
        }

        vehicle_list.insert(vehicle)

        print()
        print(
            "INSERT successful:",
            vehicle_number
        )

    # --------------------------------------------------------
    # TRAVERSE
    # --------------------------------------------------------

    print()
    print("LINKED LIST - TRAVERSE")
    print("-" * 65)

    records = vehicle_list.traverse()

    if records:

        for index, vehicle in enumerate(
            records,
            start=1
        ):

            print(
                index,
                "->",
                vehicle["vehicle_number"],
                "|",
                vehicle["owner_name"],
                "|",
                vehicle["vehicle_type"],
                "| Slot:",
                vehicle["parking_slot"]
            )

    else:

        print("Linked List is empty.")

    print()
    print(
        "Linked List size:",
        vehicle_list.size
    )

    # --------------------------------------------------------
    # SEARCH
    # --------------------------------------------------------

    print()
    print("LINKED LIST - SEARCH")
    print("-" * 65)

    search_vehicle = input(
        "Enter vehicle number to search "
        "(or press Enter to skip): "
    ).strip()

    if search_vehicle:

        found = vehicle_list.search(
            field_name="vehicle_number",
            field_value=search_vehicle
        )

        if found:

            print()
            print("SEARCH successful.")
            print("Vehicle found:")
            print(found)

        else:

            print()
            print("Vehicle not found.")

    # --------------------------------------------------------
    # DELETE
    # --------------------------------------------------------

    print()
    print("LINKED LIST - DELETE")
    print("-" * 65)

    delete_vehicle = input(
        "Enter vehicle number to delete "
        "(or press Enter to skip): "
    ).strip()

    if delete_vehicle:

        deleted = vehicle_list.delete_by_field(
            "vehicle_number",
            delete_vehicle
        )

        if deleted:

            print()
            print(
                "DELETE successful:",
                delete_vehicle
            )

        else:

            print()
            print(
                "Vehicle not found. "
                "Nothing was deleted."
            )

        # ----------------------------------------------------
        # TRAVERSE AFTER DELETE
        # ----------------------------------------------------

        print()
        print("LINKED LIST - TRAVERSE AFTER DELETE")
        print("-" * 65)

        remaining = vehicle_list.traverse()

        if remaining:

            for vehicle in remaining:

                print(
                    vehicle["vehicle_number"],
                    "|",
                    vehicle["owner_name"],
                    "| Slot:",
                    vehicle["parking_slot"]
                )

        else:

            print("Linked List is empty.")

    print()
    print("LINKED LIST OPERATIONS COMPLETED.")


# ============================================================
# STACK
# ============================================================

def stack_demo():

    print()
    print("=" * 65)
    print("PHASE 1 - STACK USING LINKED LIST")
    print("=" * 65)

    stack = LinkedListStack()

    # --------------------------------------------------------
    # PUSH
    # --------------------------------------------------------

    print()
    print("STACK - PUSH")
    print("-" * 65)

    count = int(
        input("Enter number of values to PUSH: ")
    )

    for i in range(count):

        value = input(
            "Enter value to push: "
        )

        stack.push(value)

        print(
            "PUSH successful:",
            value
        )

    # --------------------------------------------------------
    # TRAVERSE
    # --------------------------------------------------------

    print()
    print("STACK - TRAVERSE")
    print("-" * 65)

    print(
        "Stack contents:",
        stack.traverse()
    )

    # --------------------------------------------------------
    # PEEK
    # --------------------------------------------------------

    print()
    print("STACK - PEEK")
    print("-" * 65)

    print(
        "Top element:",
        stack.peek()
    )

    # --------------------------------------------------------
    # POP
    # --------------------------------------------------------

    print()
    print("STACK - POP")
    print("-" * 65)

    pop_choice = input(
        "Do you want to POP a value? (yes/no): "
    ).strip().lower()

    if pop_choice == "yes":

        popped = stack.pop()

        print(
            "POP successful:",
            popped
        )

    else:

        print(
            "POP operation skipped."
        )

    # --------------------------------------------------------
    # FINAL STACK
    # --------------------------------------------------------

    print()
    print("STACK AFTER POP")
    print("-" * 65)

    print(
        stack.traverse()
    )

    print()
    print("STACK OPERATIONS COMPLETED.")


# ============================================================
# QUEUE
# ============================================================

def queue_demo():

    print()
    print("=" * 65)
    print("PHASE 1 - QUEUE USING LINKED LIST")
    print("=" * 65)

    queue = LinkedListQueue()

    # --------------------------------------------------------
    # ENQUEUE
    # --------------------------------------------------------

    print()
    print("QUEUE - ENQUEUE")
    print("-" * 65)

    count = int(
        input("Enter number of vehicles to ENQUEUE: ")
    )

    for i in range(count):

        vehicle_number = input(
            "Enter vehicle number: "
        ).strip()

        queue.enqueue(vehicle_number)

        print(
            "ENQUEUE successful:",
            vehicle_number
        )

    # --------------------------------------------------------
    # TRAVERSE
    # --------------------------------------------------------

    print()
    print("QUEUE - TRAVERSE")
    print("-" * 65)

    print(
        "Queue contents:",
        queue.traverse()
    )

    # --------------------------------------------------------
    # PEEK
    # --------------------------------------------------------

    print()
    print("QUEUE - PEEK")
    print("-" * 65)

    print(
        "Front vehicle:",
        queue.peek()
    )

    # --------------------------------------------------------
    # DEQUEUE
    # --------------------------------------------------------

    print()
    print("QUEUE - DEQUEUE")
    print("-" * 65)

    dequeue_choice = input(
        "Do you want to DEQUEUE a vehicle? (yes/no): "
    ).strip().lower()

    if dequeue_choice == "yes":

        removed = queue.dequeue()

        print(
            "DEQUEUE successful:",
            removed
        )

    else:

        print(
            "DEQUEUE operation skipped."
        )

    # --------------------------------------------------------
    # FINAL QUEUE
    # --------------------------------------------------------

    print()
    print("QUEUE AFTER DEQUEUE")
    print("-" * 65)

    print(
        queue.traverse()
    )

    print()
    print("QUEUE OPERATIONS COMPLETED.")


# ============================================================
# EXPRESSION HANDLING USING STACK
# ============================================================

def expression_demo():

    print()
    print("=" * 65)
    print("PHASE 1 - EXPRESSION HANDLING USING STACK")
    print("=" * 65)

    expression = input(
        "Enter arithmetic expression: "
    ).strip()

    try:

        # ----------------------------------------------------
        # INFIX TO POSTFIX
        # ----------------------------------------------------

        postfix = infix_to_postfix(
            expression
        )

        print()
        print("INFIX EXPRESSION")
        print("-" * 65)

        print(
            expression
        )

        print()
        print("POSTFIX EXPRESSION")
        print("-" * 65)

        print(
            postfix
        )

        # ----------------------------------------------------
        # EVALUATION
        # ----------------------------------------------------

        result = evaluate_postfix(
            postfix
        )

        print()
        print("POSTFIX EVALUATION")
        print("-" * 65)

        print(
            "Result:",
            result
        )

        print()
        print(
            "Expression handling completed "
            "using Stack."
        )

    except Exception as error:

        print()
        print(
            "Expression error:",
            error
        )


# ============================================================
# RUN ALL PHASE 1 OPERATIONS
# ============================================================

def run_all():

    print()
    print("=" * 65)
    print("        PARKFLOW - PHASE 1")
    print("        COMPLETE VERIFICATION")
    print("=" * 65)

    linked_list_demo()

    stack_demo()

    queue_demo()

    expression_demo()

    print()
    print("=" * 65)
    print("        PHASE 1 STATUS: IMPLEMENTED")
    print("=" * 65)


# ============================================================
# MAIN MENU
# ============================================================

def main():

    while True:

        print()
        print("=" * 65)
        print("        PARKFLOW - PHASE 1")
        print("        TERMINAL DEMONSTRATION")
        print("=" * 65)

        print()
        print("1. Linked List")
        print("2. Stack using Linked List")
        print("3. Queue using Linked List")
        print("4. Expression Handling using Stack")
        print("5. Run All Phase 1 Operations")
        print("6. Exit")

        print()

        choice = input(
            "Enter your choice: "
        ).strip()

        if choice == "1":

            linked_list_demo()

        elif choice == "2":

            stack_demo()

        elif choice == "3":

            queue_demo()

        elif choice == "4":

            expression_demo()

        elif choice == "5":

            run_all()

        elif choice == "6":

            print()
            print(
                "Phase 1 demonstration ended."
            )

            break

        else:

            print()
            print(
                "Invalid choice."
            )


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    main()
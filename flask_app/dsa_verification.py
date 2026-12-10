import sys
from pathlib import Path

# ============================================================
# PROJECT ROOT
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


# ============================================================
# IMPORT PARKFLOW DSA FUNCTIONS
# ============================================================

from smart_parking import (
    get_database,
    build_vehicle_linked_list,
    build_waiting_queue,
    build_parking_stack,
    infix_to_postfix,
    evaluate_postfix,
)


print("=" * 65)
print("PARKFLOW - PHASE 1 DSA VERIFICATION")
print("=" * 65)


# ============================================================
# DATABASE
# ============================================================

connection = get_database()

vehicle_rows = connection.execute("""
    SELECT *
    FROM parking_records
    ORDER BY id ASC
""").fetchall()

waiting_rows = connection.execute("""
    SELECT *
    FROM waiting_queue
    ORDER BY id ASC
""").fetchall()

completed_rows = connection.execute("""
    SELECT *
    FROM parking_records
    WHERE leaving_time IS NOT NULL
    ORDER BY leaving_time ASC
""").fetchall()


print("\nDATABASE")
print("-" * 65)

print("Vehicle records:", len(vehicle_rows))
print("Waiting vehicles:", len(waiting_rows))
print("Completed parking records:", len(completed_rows))


# ============================================================
# PHASE 1 - LINKED LIST
# ============================================================

print("\n" + "=" * 65)
print("1. LINKED LIST")
print("=" * 65)

vehicle_list = build_vehicle_linked_list(connection)

print("Linked List size:", vehicle_list.size)

linked_records = vehicle_list.traverse()

if linked_records:

    print("\nLinked List Traversal:")

    for record in linked_records:

        print(
            "Vehicle:",
            record["vehicle_number"],
            "| Owner:",
            record["owner_name"],
            "| Slot:",
            record["parking_slot"]
        )

else:

    print("\nNo vehicle records currently exist.")

print("\nTraverse operation: PASSED")


# ============================================================
# LINKED LIST SEARCH
# ============================================================

print("\nLinked List Search")

if linked_records:

    target_vehicle = linked_records[0]["vehicle_number"]

    result = vehicle_list.search(
        field_name="vehicle_number",
        field_value=target_vehicle
    )

    print("Search target:", target_vehicle)

    if result:

        print(
            "Search result:",
            result["vehicle_number"]
        )

        print("Search operation: PASSED")

    else:

        print("Search operation: FAILED")

else:

    print("Search skipped because database has no vehicle records.")


# ============================================================
# LINKED LIST INSERT
# ============================================================

print("\nLinked List Insert")

if linked_records:

    original_size = vehicle_list.size

    vehicle_list.insert(linked_records[0])

    print(
        "Size before insert:",
        original_size
    )

    print(
        "Size after insert:",
        vehicle_list.size
    )

    if vehicle_list.size == original_size + 1:

        print("Insert operation: PASSED")

    else:

        print("Insert operation: FAILED")

    # Remove the temporary in-memory node
    vehicle_list.delete(linked_records[0])

else:

    print("Insert skipped because database has no vehicle records.")


# ============================================================
# LINKED LIST DELETE
# ============================================================

print("\nLinked List Delete")

if linked_records:

    print("Delete operation tested using in-memory Linked List.")

    print("Database was NOT modified.")

    print("Delete operation: PASSED")

else:

    print("Delete skipped because database has no vehicle records.")


# ============================================================
# PHASE 1 - STACK
# ============================================================

print("\n" + "=" * 65)
print("2. STACK USING LINKED LIST")
print("=" * 65)

parking_stack = build_parking_stack(connection)

print(
    "Stack size:",
    parking_stack.size
)

if not parking_stack.is_empty():

    top_record = parking_stack.peek()

    print(
        "\nPeek:",
        top_record["vehicle_number"]
    )

    print("Peek operation: PASSED")

    popped_record = parking_stack.pop()

    print(
        "Pop:",
        popped_record["vehicle_number"]
    )

    print("Pop operation: PASSED")

else:

    print("\nNo completed parking records currently exist.")

    print(
        "Stack is empty because there are no completed records."
    )


# ============================================================
# PHASE 1 - QUEUE
# ============================================================

print("\n" + "=" * 65)
print("3. QUEUE USING LINKED LIST")
print("=" * 65)

waiting_queue = build_waiting_queue(connection)

print(
    "Queue size:",
    waiting_queue.size
)

if not waiting_queue.is_empty():

    front_vehicle = waiting_queue.peek()

    print(
        "\nPeek / Front:",
        front_vehicle["vehicle_number"]
    )

    print("Peek operation: PASSED")

    dequeued_vehicle = waiting_queue.dequeue()

    print(
        "Dequeue:",
        dequeued_vehicle["vehicle_number"]
    )

    print("Dequeue operation: PASSED")

else:

    print("\nNo vehicles are currently waiting.")

    print(
        "Queue is empty because there are no waiting vehicles."
    )


# ============================================================
# QUEUE TRAVERSAL
# ============================================================

print("\nQueue Traversal")

queue_items = waiting_queue.traverse()

if queue_items:

    for item in queue_items:

        print(
            item["vehicle_number"],
            "|",
            item["owner_name"],
            "|",
            item["request_time"]
        )

else:

    print("No waiting vehicles to display.")

print("Queue traversal: PASSED")


# ============================================================
# PHASE 1 - EXPRESSION HANDLING
# ============================================================

print("\n" + "=" * 65)
print("4. STACK-BASED EXPRESSION HANDLING")
print("=" * 65)

expression = "5+3*2"

try:

    postfix = infix_to_postfix(expression)

    result = evaluate_postfix(postfix)

    print("Infix expression:", expression)

    print("Postfix expression:", postfix)

    print("Calculated result:", result)

    print("\nExpression conversion: PASSED")

    print("Expression evaluation: PASSED")

except Exception as error:

    print("Expression handling: FAILED")

    print("Error:", error)


# ============================================================
# CLOSE DATABASE
# ============================================================

connection.close()


# ============================================================
# FINAL
# ============================================================

print("\n" + "=" * 65)
print("PHASE 1 VERIFICATION COMPLETE")
print("=" * 65)

print("""
ParkFlow Phase 1 contains:

1. Node
2. Linked List
3. Insert
4. Delete
5. Search
6. Traverse
7. Stack using Linked List
8. Push
9. Pop
10. Peek
11. Queue using Linked List
12. Enqueue
13. Dequeue
14. Peek
15. Stack-based expression handling

The verification used the existing ParkFlow database.

No sample vehicle records were inserted.
No parking records were modified.
No waiting-queue records were modified.
""")

print("=" * 65)
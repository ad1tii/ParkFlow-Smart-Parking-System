import sqlite3
from datetime import datetime
from pathlib import Path
from time import perf_counter


# ============================================================
# APPLICATION SETTINGS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DATABASE_NAME = str(BASE_DIR / "parking.db")
TOTAL_SLOTS = 20


# ============================================================
# DATABASE
# ============================================================

def get_database():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():
    connection = get_database()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS staff_accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            staff_name TEXT NOT NULL,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS parking_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_number TEXT NOT NULL,
            owner_name TEXT NOT NULL,
            vehicle_type TEXT NOT NULL,
            parking_slot TEXT NOT NULL,
            entry_time TEXT NOT NULL,
            leaving_time TEXT
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS waiting_queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_number TEXT NOT NULL,
            owner_name TEXT NOT NULL,
            vehicle_type TEXT NOT NULL,
            request_time TEXT NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            parking_record_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            duration_minutes INTEGER NOT NULL,
            payment_method TEXT NOT NULL,
            payment_time TEXT NOT NULL,
            payment_status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# ============================================================
# PARKING SLOT MANAGEMENT
# ============================================================

def get_all_slots():

    slots = []

    for number in range(1, TOTAL_SLOTS + 1):
        slots.append("A" + str(number).zfill(2))

    return slots


def get_occupied_slots(connection):

    records = connection.execute("""
        SELECT parking_slot
        FROM parking_records
        WHERE leaving_time IS NULL
    """).fetchall()

    occupied = set()

    for record in records:
        occupied.add(record["parking_slot"])

    return occupied


def get_available_slots(connection):

    all_slots = get_all_slots()
    occupied_slots = get_occupied_slots(connection)

    available = []

    for slot in all_slots:

        if slot not in occupied_slots:
            available.append(slot)

    return available


# ============================================================
# PHASE 1 — LINEAR DATA STRUCTURES
# ============================================================
#
# Implemented:
# 1. Linked List
# 2. Insert / Delete / Traverse
# 3. Stack using Linked List
# 4. Push / Pop / Peek
# 5. Queue using Linked List
# 6. Enqueue / Dequeue / Peek
# 7. Expression handling using Stack
#
# These structures operate internally.
# ============================================================


# ============================================================
# NODE
# ============================================================

class ListNode:

    def __init__(self, data):

        self.data = data
        self.next = None


# ============================================================
# LINKED LIST
# ============================================================

class LinkedList:

    def __init__(self):

        self.head = None
        self.tail = None
        self.size = 0


    def insert(self, data):

        node = ListNode(data)

        if self.head is None:

            self.head = node
            self.tail = node

        else:

            self.tail.next = node
            self.tail = node

        self.size += 1

        return node


    def insert_front(self, data):

        node = ListNode(data)

        if self.head is None:

            self.head = node
            self.tail = node

        else:

            node.next = self.head
            self.head = node

        self.size += 1

        return node


    def delete(self, data):

        if self.head is None:
            return False

        if self.head.data == data:

            self.head = self.head.next
            self.size -= 1

            if self.head is None:
                self.tail = None

            return True

        current = self.head

        while current.next is not None:

            if current.next.data == data:

                current.next = current.next.next
                self.size -= 1

                if current.next is None:
                    self.tail = current

                return True

            current = current.next

        return False


    def delete_by_field(self, field_name, field_value):

        if self.head is None:
            return False

        current = self.head
        previous = None

        while current is not None:

            if (
                isinstance(current.data, dict)
                and current.data.get(field_name) == field_value
            ):

                if current is self.head:

                    self.head = current.next

                    if self.head is None:
                        self.tail = None

                else:

                    previous.next = current.next

                    if current.next is None:
                        self.tail = previous

                self.size -= 1

                return True

            previous = current
            current = current.next

        return False


    def search(
        self,
        field_name=None,
        field_value=None,
        match=None
    ):

        current = self.head

        while current is not None:

            if match is not None:

                if match(current.data):
                    return current.data

            elif (
                isinstance(current.data, dict)
                and field_name is not None
            ):

                if current.data.get(field_name) == field_value:
                    return current.data

            elif current.data == field_value:

                return current.data

            current = current.next

        return None


    def traverse(self):

        items = []
        current = self.head

        while current is not None:

            items.append(current.data)
            current = current.next

        return items


# ============================================================
# STACK USING LINKED LIST
# ============================================================

class LinkedListStack:

    def __init__(self):

        self.top = None
        self.size = 0


    def push(self, data):

        node = ListNode(data)

        node.next = self.top
        self.top = node

        self.size += 1

        return node


    def pop(self):

        if self.is_empty():
            return None

        popped = self.top

        self.top = self.top.next
        self.size -= 1

        return popped.data


    def peek(self):

        if self.is_empty():
            return None

        return self.top.data


    def is_empty(self):

        return self.top is None


    def traverse(self):

        items = []

        current = self.top

        while current is not None:

            items.append(current.data)
            current = current.next

        return items


# ============================================================
# QUEUE USING LINKED LIST
# ============================================================

class LinkedListQueue:

    def __init__(self):

        self.front = None
        self.rear = None
        self.size = 0


    def enqueue(self, data):

        node = ListNode(data)

        if self.rear is None:

            self.front = node
            self.rear = node

        else:

            self.rear.next = node
            self.rear = node

        self.size += 1

        return node


    def dequeue(self):

        if self.is_empty():
            return None

        removed = self.front

        self.front = self.front.next

        if self.front is None:
            self.rear = None

        self.size -= 1

        return removed.data


    def peek(self):

        if self.is_empty():
            return None

        return self.front.data


    def is_empty(self):

        return self.front is None


    def traverse(self):

        items = []

        current = self.front

        while current is not None:

            items.append(current.data)
            current = current.next

        return items


# ============================================================
# PHASE 1 — EXPRESSION HANDLING
# ============================================================

def tokenize_expression(expression):

    tokens = []
    number = ""

    for character in expression:

        if character.isdigit() or character == ".":

            number += character

        else:

            if number:

                if "." in number:
                    tokens.append(float(number))
                else:
                    tokens.append(int(number))

                number = ""

            if character in "+-*/^()":
                tokens.append(character)

    if number:

        if "." in number:
            tokens.append(float(number))
        else:
            tokens.append(int(number))

    return tokens


def infix_to_postfix(expression):

    precedence = {
        "+": 1,
        "-": 1,
        "*": 2,
        "/": 2,
        "^": 3
    }

    output = []
    stack = LinkedListStack()

    tokens = tokenize_expression(expression)

    for token in tokens:

        if isinstance(token, (int, float)):

            output.append(token)

        elif token == "(":

            stack.push(token)

        elif token == ")":

            while (
                not stack.is_empty()
                and stack.peek() != "("
            ):

                output.append(stack.pop())

            if stack.is_empty():
                raise ValueError(
                    "Mismatched parenthesis"
                )

            stack.pop()

        elif token in precedence:

            while (
                not stack.is_empty()
                and stack.peek() in precedence
            ):

                previous = stack.peek()

                if (
                    precedence[previous]
                    > precedence[token]
                    or (
                        precedence[previous]
                        == precedence[token]
                        and token != "^"
                    )
                ):

                    output.append(
                        stack.pop()
                    )

                else:

                    break

            stack.push(token)

        else:

            raise ValueError(
                "Unsupported expression token"
            )

    while not stack.is_empty():

        symbol = stack.pop()

        if symbol == "(":

            raise ValueError(
                "Mismatched parenthesis"
            )

        output.append(symbol)

    return " ".join(
        str(value)
        for value in output
    )


def evaluate_postfix(postfix_expression):

    stack = LinkedListStack()

    tokens = postfix_expression.split()

    for token in tokens:

        if token.replace(".", "", 1).isdigit():

            if "." in token:
                stack.push(float(token))
            else:
                stack.push(int(token))

        elif token in "+-*/^":

            if stack.size < 2:
                raise ValueError(
                    "Invalid postfix expression"
                )

            right = stack.pop()
            left = stack.pop()

            if token == "+":

                result = left + right

            elif token == "-":

                result = left - right

            elif token == "*":

                result = left * right

            elif token == "/":

                if right == 0:
                    raise ZeroDivisionError(
                        "Division by zero"
                    )

                result = left / right

            elif token == "^":

                result = left ** right

            stack.push(result)

        else:

            raise ValueError(
                "Invalid token in postfix expression"
            )

    if stack.size != 1:

        raise ValueError(
            "Expression could not be evaluated"
        )

    return stack.pop()


# ============================================================
# REAL PROJECT DATA
# ============================================================

def vehicle_records_to_dict_list(connection):

    rows = connection.execute("""
        SELECT *
        FROM parking_records
        ORDER BY id ASC
    """).fetchall()

    return [
        dict(row)
        for row in rows
    ]


def waiting_queue_to_dict_list(connection):

    rows = connection.execute("""
        SELECT *
        FROM waiting_queue
        ORDER BY id ASC
    """).fetchall()

    return [
        dict(row)
        for row in rows
    ]


# ============================================================
# LINKED LIST — REAL VEHICLE RECORDS
# ============================================================

def build_vehicle_linked_list(connection):

    vehicle_list = LinkedList()

    records = vehicle_records_to_dict_list(
        connection
    )

    for vehicle in records:

        vehicle_list.insert(vehicle)

    return vehicle_list


# ============================================================
# QUEUE — REAL WAITING VEHICLES
# ============================================================

def build_waiting_queue(connection):

    queue = LinkedListQueue()

    records = waiting_queue_to_dict_list(
        connection
    )

    for vehicle in records:

        queue.enqueue(vehicle)

    return queue


# ============================================================
# STACK — COMPLETED PARKING HISTORY
# ============================================================

def build_parking_stack(connection):

    stack = LinkedListStack()

    records = connection.execute("""
        SELECT
            parking_records.id,
            parking_records.vehicle_number,
            parking_records.owner_name,
            parking_records.vehicle_type,
            parking_records.parking_slot,
            parking_records.entry_time,
            parking_records.leaving_time,
            payments.amount,
            payments.duration_minutes,
            payments.payment_method,
            payments.payment_time,
            payments.payment_status

        FROM parking_records

        LEFT JOIN payments
        ON parking_records.id =
           payments.parking_record_id

        WHERE parking_records.leaving_time
              IS NOT NULL

        ORDER BY parking_records.leaving_time ASC
    """).fetchall()

    for record in records:

        stack.push(dict(record))

    return stack


# ============================================================
# PHASE 2 — HIERARCHICAL AND GRAPH STRUCTURES
# ============================================================


# ============================================================
# TREE NODE
# ============================================================

class TreeNode:

    def __init__(self, value):

        self.value = value
        self.left = None
        self.right = None


# ============================================================
# BINARY TREE
# ============================================================

class BinaryTree:

    def __init__(self, root=None):

        self.root = root


    def inorder(self, node=None):

        if node is None:
            node = self.root

        if node is None:
            return []

        left = []

        if node.left is not None:

            left = self.inorder(
                node.left
            )

        right = []

        if node.right is not None:

            right = self.inorder(
                node.right
            )

        return (
            left
            + [node.value]
            + right
        )


    def preorder(self, node=None):

        if node is None:
            node = self.root

        if node is None:
            return []

        left = []

        if node.left is not None:

            left = self.preorder(
                node.left
            )

        right = []

        if node.right is not None:

            right = self.preorder(
                node.right
            )

        return (
            [node.value]
            + left
            + right
        )


    def postorder(self, node=None):

        if node is None:
            node = self.root

        if node is None:
            return []

        left = []

        if node.left is not None:

            left = self.postorder(
                node.left
            )

        right = []

        if node.right is not None:

            right = self.postorder(
                node.right
            )

        return (
            left
            + right
            + [node.value]
        )


# ============================================================
# BINARY SEARCH TREE
# ============================================================

class BSTNode:

    def __init__(self, value):

        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:

    def __init__(self):

        self.root = None


    def insert(self, value):

        def _insert(node, value):

            if node is None:

                return BSTNode(value)

            if value < node.value:

                node.left = _insert(
                    node.left,
                    value
                )

            elif value > node.value:

                node.right = _insert(
                    node.right,
                    value
                )

            return node

        self.root = _insert(
            self.root,
            value
        )


    def inorder(self, node=None):

        if node is None:
            node = self.root

        if node is None:
            return []

        left = []

        if node.left is not None:

            left = self.inorder(
                node.left
            )

        right = []

        if node.right is not None:

            right = self.inorder(
                node.right
            )

        return (
            left
            + [node.value]
            + right
        )


# ============================================================
# GRAPH
# ============================================================

class Graph:

    def __init__(self):

        self.adjacency = {}


    def add_vertex(self, vertex):

        if vertex not in self.adjacency:

            self.adjacency[vertex] = []


    def add_edge(
        self,
        source,
        destination
    ):

        self.add_vertex(source)
        self.add_vertex(destination)

        self.adjacency[source].append(
            destination
        )


    def bfs(self, start):

        if start not in self.adjacency:
            return []

        visited = {start}
        queue = [start]
        order = []

        while queue:

            vertex = queue.pop(0)

            order.append(vertex)

            for neighbor in self.adjacency.get(
                vertex,
                []
            ):

                if neighbor not in visited:

                    visited.add(neighbor)

                    queue.append(neighbor)

        return order


    def dfs(
        self,
        start,
        visited=None
    ):

        if start not in self.adjacency:
            return []

        if visited is None:
            visited = set()

        visited.add(start)

        order = [start]

        for neighbor in self.adjacency.get(
            start,
            []
        ):

            if neighbor not in visited:

                order.extend(
                    self.dfs(
                        neighbor,
                        visited
                    )
                )

        return order


# ============================================================
# PHASE 2 — REAL PARKFLOW DATA
# ============================================================

def build_parking_slot_tree(connection):

    slots = get_all_slots()

    def build_tree(slot_list):

        if not slot_list:
            return None

        middle = len(slot_list) // 2

        node = TreeNode(
            slot_list[middle]
        )

        node.left = build_tree(
            slot_list[:middle]
        )

        node.right = build_tree(
            slot_list[middle + 1:]
        )

        return node

    root = build_tree(slots)

    return BinaryTree(root)


def build_parking_slot_bst(connection):

    bst = BinarySearchTree()

    slots = get_all_slots()

    for slot in slots:

        bst.insert(slot)

    return bst


def build_parking_graph(connection):

    graph = Graph()

    slots = get_all_slots()

    for slot in slots:

        graph.add_vertex(slot)

    for index in range(
        len(slots) - 1
    ):

        current_slot = slots[index]
        next_slot = slots[index + 1]

        graph.add_edge(
            current_slot,
            next_slot
        )

        graph.add_edge(
            next_slot,
            current_slot
        )

    return graph


def run_phase2_algorithms(connection):

    print()
    print("=" * 65)
    print(
        "PARKFLOW - PHASE 2 ALGORITHM VERIFICATION"
    )
    print("=" * 65)

    # --------------------------------------------------------
    # BINARY TREE
    # --------------------------------------------------------

    parking_tree = build_parking_slot_tree(
        connection
    )

    tree_inorder = parking_tree.inorder()
    tree_preorder = parking_tree.preorder()
    tree_postorder = parking_tree.postorder()

    print()
    print("BINARY TREE")
    print("-" * 65)

    print("Inorder Traversal :")
    print(tree_inorder)

    print("Preorder Traversal :")
    print(tree_preorder)

    print("Postorder Traversal :")
    print(tree_postorder)

    # --------------------------------------------------------
    # BINARY SEARCH TREE
    # --------------------------------------------------------

    parking_bst = build_parking_slot_bst(
        connection
    )

    bst_inorder = parking_bst.inorder()

    print()
    print("BINARY SEARCH TREE")
    print("-" * 65)

    print("BST Inorder Traversal :")
    print(bst_inorder)

    # --------------------------------------------------------
    # GRAPH
    # --------------------------------------------------------

    parking_graph = build_parking_graph(
        connection
    )

    first_slot = get_all_slots()[0]

    graph_bfs = parking_graph.bfs(
        first_slot
    )

    graph_dfs = parking_graph.dfs(
        first_slot
    )

    print()
    print("GRAPH")
    print("-" * 65)

    print(
        "BFS starting from",
        first_slot,
        ":"
    )

    print(graph_bfs)

    print(
        "DFS starting from",
        first_slot,
        ":"
    )

    print(graph_dfs)

    print()
    print(
        "PHASE 2 STATUS: IMPLEMENTED"
    )

    print(
        "Algorithms executed using "
        "ParkFlow parking-slot data."
    )

    print(
        "Results are internal and are not "
        "displayed to website users."
    )

    print("=" * 65)
    print()

    return {
        "tree_inorder": tree_inorder,
        "tree_preorder": tree_preorder,
        "tree_postorder": tree_postorder,
        "bst_inorder": bst_inorder,
        "graph_bfs": graph_bfs,
        "graph_dfs": graph_dfs
    }


# ============================================================
# PHASE 3 — SEARCHING AND SORTING
# ============================================================


# ============================================================
# BASIC LINEAR SEARCH
# ============================================================

def linear_search(items, target):

    for index, item in enumerate(items):

        if item == target:
            return index

    return -1


# ============================================================
# BASIC BINARY SEARCH
# ============================================================

def binary_search(items, target):

    left = 0
    right = len(items) - 1

    while left <= right:

        middle = (
            left + right
        ) // 2

        if items[middle] == target:

            return middle

        if items[middle] < target:

            left = middle + 1

        else:

            right = middle - 1

    return -1


# ============================================================
# MERGE SORT
# ============================================================

def merge_sort(items):

    if len(items) <= 1:

        return items[:]

    middle = len(items) // 2

    left = merge_sort(
        items[:middle]
    )

    right = merge_sort(
        items[middle:]
    )

    merged = []

    left_index = 0
    right_index = 0

    while (
        left_index < len(left)
        and right_index < len(right)
    ):

        if (
            left[left_index]
            <= right[right_index]
        ):

            merged.append(
                left[left_index]
            )

            left_index += 1

        else:

            merged.append(
                right[right_index]
            )

            right_index += 1

    merged.extend(
        left[left_index:]
    )

    merged.extend(
        right[right_index:]
    )

    return merged


# ============================================================
# QUICK SORT
# ============================================================

def quick_sort(items):

    if len(items) <= 1:

        return items[:]

    pivot = items[
        len(items) // 2
    ]

    left = [
        item
        for item in items
        if item < pivot
    ]

    middle = [
        item
        for item in items
        if item == pivot
    ]

    right = [
        item
        for item in items
        if item > pivot
    ]

    return (
        quick_sort(left)
        + middle
        + quick_sort(right)
    )


# ============================================================
# PHASE 3 — SORT RECORDS USING A KEY
# ============================================================

def merge_sort_records(
    records,
    key_function
):

    if len(records) <= 1:

        return records[:]

    middle = len(records) // 2

    left = merge_sort_records(
        records[:middle],
        key_function
    )

    right = merge_sort_records(
        records[middle:],
        key_function
    )

    merged = []

    left_index = 0
    right_index = 0

    while (
        left_index < len(left)
        and right_index < len(right)
    ):

        left_key = key_function(
            left[left_index]
        )

        right_key = key_function(
            right[right_index]
        )

        if left_key <= right_key:

            merged.append(
                left[left_index]
            )

            left_index += 1

        else:

            merged.append(
                right[right_index]
            )

            right_index += 1

    merged.extend(
        left[left_index:]
    )

    merged.extend(
        right[right_index:]
    )

    return merged


def quick_sort_records(
    records,
    key_function
):

    if len(records) <= 1:

        return records[:]

    pivot = records[
        len(records) // 2
    ]

    pivot_key = key_function(pivot)

    left = []
    middle = []
    right = []

    for record in records:

        record_key = key_function(record)

        if record_key < pivot_key:

            left.append(record)

        elif record_key > pivot_key:

            right.append(record)

        else:

            middle.append(record)

    return (
        quick_sort_records(
            left,
            key_function
        )
        + middle
        + quick_sort_records(
            right,
            key_function
        )
    )


# ============================================================
# PHASE 3 — SEARCH ACTUAL VEHICLE RECORDS
# ============================================================

def binary_search_vehicle_records(
    records,
    target
):

    if not records:
        return None

    target = str(target).strip().upper()

    sorted_records = merge_sort_records(
        records,
        lambda record:
            str(
                record.get(
                    "vehicle_number",
                    ""
                )
            ).upper()
    )

    left = 0
    right = len(sorted_records) - 1

    found_index = -1

    while left <= right:

        middle = (
            left + right
        ) // 2

        current_value = str(
            sorted_records[middle].get(
                "vehicle_number",
                ""
            )
        ).upper()

        if current_value == target:

            found_index = middle
            break

        elif current_value < target:

            left = middle + 1

        else:

            right = middle - 1

    if found_index == -1:

        return None

    # --------------------------------------------------------
    # If the vehicle has multiple historical records,
    # locate all matching records and return the latest one.
    # --------------------------------------------------------

    matching_records = []

    index = found_index

    while index >= 0:

        current_value = str(
            sorted_records[index].get(
                "vehicle_number",
                ""
            )
        ).upper()

        if current_value != target:
            break

        matching_records.append(
            sorted_records[index]
        )

        index -= 1

    index = found_index + 1

    while index < len(sorted_records):

        current_value = str(
            sorted_records[index].get(
                "vehicle_number",
                ""
            )
        ).upper()

        if current_value != target:
            break

        matching_records.append(
            sorted_records[index]
        )

        index += 1

    if not matching_records:
        return None

    matching_records.sort(
        key=lambda record:
            record.get("id", 0),
        reverse=True
    )

    return matching_records[0]


def linear_search_vehicle_records(
    records,
    field_name,
    target
):
    target = str(target).strip().upper()
    matching_records = []

    for record in records:
        value = str(
            record.get(field_name, "")
        ).strip().upper()

        if value == target:
            matching_records.append(record)

    return matching_records if matching_records else None


# ============================================================
# MAIN PHASE 3 SEARCH FUNCTION
# ============================================================

def search_parking_records(
    records,
    search_field,
    search_value
):

    if not search_value:
        return None

    search_value = str(
        search_value
    ).strip()

    if not search_value:
        return None

    # --------------------------------------------------------
    # VEHICLE NUMBER → BINARY SEARCH
    # --------------------------------------------------------

    if search_field == "vehicle_number":

        return binary_search_vehicle_records(
            records,
            search_value
        )

    # --------------------------------------------------------
    # OWNER NAME → LINEAR SEARCH
    # --------------------------------------------------------

    if search_field == "owner_name":

        return linear_search_vehicle_records(
            records,
            "owner_name",
            search_value
        )

    # --------------------------------------------------------
    # PARKING SLOT → LINEAR SEARCH
    # --------------------------------------------------------

    if search_field == "parking_slot":

        return linear_search_vehicle_records(
            records,
            "parking_slot",
            search_value
        )

    return None


# ============================================================
# PHASE 3 — SORT ACTUAL PARKING RECORDS
# ============================================================

def sort_parking_records(
    records,
    sort_field
):

    if not records:
        return []

    # --------------------------------------------------------
    # VEHICLE NUMBER → MERGE SORT
    # --------------------------------------------------------

    if sort_field == "vehicle_number":

        return merge_sort_records(
            records,
            lambda record:
                str(
                    record.get(
                        "vehicle_number",
                        ""
                    )
                ).upper()
        )

    # --------------------------------------------------------
    # OWNER NAME → QUICK SORT
    # --------------------------------------------------------

    if sort_field == "owner_name":

        return quick_sort_records(
            records,
            lambda record:
                str(
                    record.get(
                        "owner_name",
                        ""
                    )
                ).upper()
        )

    # --------------------------------------------------------
    # PARKING SLOT → MERGE SORT
    # --------------------------------------------------------

    if sort_field == "parking_slot":

        return merge_sort_records(
            records,
            lambda record:
                str(
                    record.get(
                        "parking_slot",
                        ""
                    )
                ).upper()
        )

    # --------------------------------------------------------
    # ENTRY TIME → QUICK SORT
    # --------------------------------------------------------

    if sort_field == "entry_time":

        return quick_sort_records(
            records,
            lambda record:
                str(
                    record.get(
                        "entry_time",
                        ""
                    )
                )
        )

    return records[:]


# ============================================================
# PHASE 3 — SORTING EFFICIENCY
# ============================================================

def compare_sorting_efficiency(values):

    merge_start = perf_counter()

    merge_result = merge_sort(values)

    merge_time = (
        perf_counter()
        - merge_start
    )

    quick_start = perf_counter()

    quick_result = quick_sort(values)

    quick_time = (
        perf_counter()
        - quick_start
    )

    return {
        "merge_sort": merge_result,
        "quick_sort": quick_result,
        "merge_time": merge_time,
        "quick_time": quick_time
    }


# ============================================================
# PHASE 3 — TERMINAL VERIFICATION
# ============================================================

def run_phase3_verification(
    records,
    search_field=None,
    search_value=None,
    sort_field=None
):

    print()
    print("=" * 65)
    print(
        "PARKFLOW - PHASE 3 SEARCHING AND SORTING"
    )
    print("=" * 65)

    print(
        "Database records available:",
        len(records)
    )

    # --------------------------------------------------------
    # SEARCH VERIFICATION
    # --------------------------------------------------------

    if search_field and search_value:

        print()
        print("SEARCH OPERATION")
        print("-" * 65)

        print(
            "Search field:",
            search_field
        )

        print(
            "Search value:",
            search_value
        )

        if search_field == "vehicle_number":

            result = binary_search_vehicle_records(
                records,
                search_value
            )

            print(
                "Internal algorithm: Binary Search"
            )

        else:

            result = linear_search_vehicle_records(
                records,
                search_field,
                search_value
            )

            print(
                "Internal algorithm: Linear Search"
            )

        if result:
            print("Search result: FOUND")

            if isinstance(result, list):
                for record in result:
                    print("Vehicle:", record.get("vehicle_number"))
                    print("Slot:", record.get("parking_slot"))
            else:
                print("Vehicle:", result.get("vehicle_number"))
                print("Slot:", result.get("parking_slot"))

        else:
            print("Search result: NOT FOUND")
            
    # --------------------------------------------------------
    # SORT VERIFICATION
    # --------------------------------------------------------

    if sort_field:

        print()
        print("SORT OPERATION")
        print("-" * 65)

        print(
            "Sort field:",
            sort_field
        )

        if sort_field in (
            "vehicle_number",
            "parking_slot"
        ):

            print(
                "Internal algorithm: Merge Sort"
            )

        else:

            print(
                "Internal algorithm: Quick Sort"
            )

        sorted_records = sort_parking_records(
            records,
            sort_field
        )

        print(
            "Records sorted:",
            len(sorted_records)
        )

        if sorted_records:

            print(
                "First record:",
                sorted_records[0].get(
                    "vehicle_number"
                )
            )

            print(
                "Last record:",
                sorted_records[-1].get(
                    "vehicle_number"
                )
            )

    print()
    print(
        "PHASE 3 STATUS: IMPLEMENTED"
    )

    print(
        "Search and sorting operate on actual "
        "ParkFlow database records."
    )

    print(
        "Algorithm details remain internal "
        "to the application."
    )

    print("=" * 65)
    print()

    return True


# ============================================================
# PHASE 4 — ALGORITHMIC PROBLEM SOLVING
# ============================================================

def greedy_parking_allocation(
    waiting_records,
    available_slots
):

    scheduled = []

    slots = list(available_slots)

    for record in waiting_records:

        if slots:

            scheduled.append({

                "vehicle_number":
                    record.get(
                        "vehicle_number"
                    ),

                "assigned_slot":
                    slots.pop(0),

                "strategy":
                    "greedy",
            })

    return scheduled



# Longest stay the fee calculator accepts (60 days). Longer durations
# point to a bad entry time and are rejected instead of priced.
MAX_FEE_MINUTES = 60 * 24 * 60


def parking_fee_dp(duration_minutes):
    """
    Bottom-up dynamic programming over minutes.

    Base cases (first 4 hours) come from the tariff slabs. After that,
    every extra started hour costs 20, so each state reuses the answer
    from one hour earlier:

        fee[m] = fee[m - 60] + 20      for m > 240
    """

    if duration_minutes <= 0:
        return 0

    if duration_minutes > MAX_FEE_MINUTES:
        raise ValueError(
            "Parking duration is too long to be valid"
        )

    dp = [0] * (duration_minutes + 1)

    for minute in range(1, duration_minutes + 1):
        if minute <= 10:
            dp[minute] = 10
        elif minute <= 30:
            dp[minute] = 20
        elif minute <= 60:
            dp[minute] = 30
        elif minute <= 120:
            dp[minute] = 50
        elif minute <= 180:
            dp[minute] = 70
        elif minute <= 240:
            dp[minute] = 90
        else:
            # Subproblem reuse: one hour less, plus one hourly charge.
            dp[minute] = dp[minute - 60] + 20

    return dp[duration_minutes]




def solve_parking_slot_backtracking(
    slot_names,
    vehicle_names
):
    slot_names = list(dict.fromkeys(slot_names))
    vehicle_names = list(vehicle_names)

    if len(vehicle_names) > len(slot_names):
        return {}

    assignment = {}

    def assign(index, used_slots):
        if index == len(vehicle_names):
            return True

        vehicle = vehicle_names[index]

        for slot in slot_names:
            if slot not in used_slots:
                assignment[slot] = vehicle
                used_slots.add(slot)

                if assign(index + 1, used_slots):
                    return True

                # Backtrack if this assignment fails.
                used_slots.remove(slot)
                del assignment[slot]

        return False

    if assign(0, set()):
        return assignment.copy()

    return {}


# ============================================================
# ACTUAL PARKING FEE
# ============================================================

def calculate_parking_fee(
    duration_minutes
):

    if duration_minutes <= 0:

        return 0

    if duration_minutes <= 10:

        expression = "10"

    elif duration_minutes <= 30:

        expression = "20"

    elif duration_minutes <= 60:

        expression = "30"

    elif duration_minutes <= 120:

        expression = "50"

    elif duration_minutes <= 180:

        expression = "70"

    elif duration_minutes <= 240:

        expression = "90"

    else:

        extra_minutes = (
            duration_minutes - 240
        )

        extra_hours = (
            extra_minutes + 59
        ) // 60

        expression = (
            "90 + "
            + str(extra_hours)
            + " * 20"
        )

    postfix = infix_to_postfix(
        expression
    )

    result = evaluate_postfix(
        postfix
    )

    return int(result)


# ============================================================
# PHASE 1 — VERIFICATION USING REAL PARKFLOW DATA
# ============================================================

def run_phase1_algorithms(connection):
    """Verify linked list, stack, queue, and expression handling."""
    vehicle_list = build_vehicle_linked_list(connection)
    completed_stack = build_parking_stack(connection)
    waiting_queue = build_waiting_queue(connection)

    expression_result = evaluate_postfix(
        infix_to_postfix("10 + 20 * 2")
    )

    result = {
        "linked_list_count": vehicle_list.size,
        "linked_list_traversal_count": len(vehicle_list.traverse()),
        "completed_stack_count": completed_stack.size,
        "waiting_queue_count": waiting_queue.size,
        "expression_result": expression_result,
    }

    print("\nPARKFLOW - PHASE 1 VERIFICATION")
    print("Linked-list records:", result["linked_list_count"])
    print("Linked-list traversal:", result["linked_list_traversal_count"])
    print("Completed records in stack:", result["completed_stack_count"])
    print("Waiting vehicles in queue:", result["waiting_queue_count"])
    print("Stack expression result (10 + 20 * 2):", expression_result)
    print("PHASE 1 STATUS:", "PASS" if expression_result == 50 and result["linked_list_count"] == result["linked_list_traversal_count"] else "CHECK")
    return result


# ============================================================
# PHASE 4 — VERIFICATION USING REAL PARKFLOW DATA
# ============================================================

def run_phase4_algorithms(connection):
    """Verify Phase 4 algorithms without modifying database records."""
    waiting_records = waiting_queue_to_dict_list(connection)
    available_slots = get_available_slots(connection)

    greedy_result = greedy_parking_allocation(
        waiting_records,
        available_slots
    )

    vehicle_numbers = [
        record["vehicle_number"] for record in waiting_records
    ]
    backtracking_result = solve_parking_slot_backtracking(
        available_slots,
        vehicle_numbers
    ) if vehicle_numbers and available_slots else {}

    completed = connection.execute("""
        SELECT duration_minutes
        FROM payments
        ORDER BY id DESC
        LIMIT 1
    """).fetchone()

    fee_duration = completed["duration_minutes"] if completed else 60
    fee_stack = calculate_parking_fee(fee_duration)
    fee_dp = parking_fee_dp(fee_duration)

    result = {
        "greedy_assignments": greedy_result,
        "backtracking_assignments": backtracking_result,
        "fee_duration_minutes": fee_duration,
        "fee_stack": fee_stack,
        "fee_dp": fee_dp,
    }

    print("\nPARKFLOW - PHASE 4 VERIFICATION")
    print("Greedy assignments:", greedy_result)
    print("Backtracking assignments:", backtracking_result)
    print("Fee for", fee_duration, "minutes - stack calculation:", fee_stack)
    print("Fee for", fee_duration, "minutes - DP calculation:", fee_dp)
    passed = fee_stack == fee_dp
    print("PHASE 4 STATUS:", "PASS" if passed else "CHECK - fee calculations differ")
    return result


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

if __name__ == "__main__":

    create_tables()
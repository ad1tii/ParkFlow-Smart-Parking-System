from smart_parking import (
    linear_search,
    binary_search,
    merge_sort,
    quick_sort,
    compare_sorting_efficiency
)


def get_values():
    print()
    count = int(input("Enter number of values: "))

    values = []

    for i in range(count):
        value = int(input("Enter value " + str(i + 1) + ": "))
        values.append(value)

    return values


def linear_search_demo():
    print()
    print("=" * 65)
    print("PHASE 3 - LINEAR SEARCH")
    print("=" * 65)

    values = get_values()

    print()
    print("INPUT DATA")
    print("-" * 65)
    print(values)

    target = int(input("Enter value to search: "))

    result = linear_search(values, target)

    print()
    print("LINEAR SEARCH RESULT")
    print("-" * 65)

    if result != -1:
        print("Value found:", target)
        print("Index:", result)
    else:
        print("Value not found.")

    print()
    print("Linear Search completed.")


def binary_search_demo():
    print()
    print("=" * 65)
    print("PHASE 3 - BINARY SEARCH")
    print("=" * 65)

    values = get_values()

    print()
    print("ORIGINAL DATA")
    print("-" * 65)
    print(values)

    sorted_values = merge_sort(values)

    print()
    print("SORTED DATA FOR BINARY SEARCH")
    print("-" * 65)
    print(sorted_values)

    target = int(input("Enter value to search: "))

    result = binary_search(sorted_values, target)

    print()
    print("BINARY SEARCH RESULT")
    print("-" * 65)

    if result != -1:
        print("Value found:", target)
        print("Index in sorted list:", result)
    else:
        print("Value not found.")

    print()
    print("Binary Search completed.")


def merge_sort_demo():
    print()
    print("=" * 65)
    print("PHASE 3 - MERGE SORT")
    print("=" * 65)

    values = get_values()

    print()
    print("ORIGINAL DATA")
    print("-" * 65)
    print(values)

    sorted_values = merge_sort(values)

    print()
    print("MERGE SORT RESULT")
    print("-" * 65)
    print(sorted_values)

    print()
    print("Merge Sort completed.")


def quick_sort_demo():
    print()
    print("=" * 65)
    print("PHASE 3 - QUICK SORT")
    print("=" * 65)

    values = get_values()

    print()
    print("ORIGINAL DATA")
    print("-" * 65)
    print(values)

    sorted_values = quick_sort(values)

    print()
    print("QUICK SORT RESULT")
    print("-" * 65)
    print(sorted_values)

    print()
    print("Quick Sort completed.")


def sorting_comparison_demo():
    print()
    print("=" * 65)
    print("PHASE 3 - SORTING EFFICIENCY COMPARISON")
    print("=" * 65)

    values = get_values()

    print()
    print("INPUT DATA")
    print("-" * 65)
    print(values)

    result = compare_sorting_efficiency(values)

    print()
    print("MERGE SORT RESULT")
    print("-" * 65)
    print(result["merge_sort"])

    print()
    print("QUICK SORT RESULT")
    print("-" * 65)
    print(result["quick_sort"])

    print()
    print("EXECUTION TIME")
    print("-" * 65)
    print("Merge Sort time :", result["merge_time"])
    print("Quick Sort time :", result["quick_time"])

    print()
    print("Sorting efficiency comparison completed.")


def run_all():
    print()
    print("=" * 65)
    print("        PARKFLOW - PHASE 3")
    print("        COMPLETE VERIFICATION")
    print("=" * 65)

    merge_sort_demo()
    quick_sort_demo()
    linear_search_demo()
    binary_search_demo()
    sorting_comparison_demo()

    print()
    print("=" * 65)
    print("        PHASE 3 STATUS: IMPLEMENTED")
    print("=" * 65)


def main():
    while True:
        print()
        print("=" * 65)
        print("        PARKFLOW - PHASE 3")
        print("        TERMINAL DEMONSTRATION")
        print("=" * 65)

        print()
        print("1. Linear Search")
        print("2. Binary Search")
        print("3. Merge Sort")
        print("4. Quick Sort")
        print("5. Sorting Efficiency Comparison")
        print("6. Run All Phase 3 Operations")
        print("7. Exit")

        print()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            linear_search_demo()

        elif choice == "2":
            binary_search_demo()

        elif choice == "3":
            merge_sort_demo()

        elif choice == "4":
            quick_sort_demo()

        elif choice == "5":
            sorting_comparison_demo()

        elif choice == "6":
            run_all()

        elif choice == "7":
            print()
            print("Phase 3 demonstration ended.")
            break

        else:
            print()
            print("Invalid choice.")


if __name__ == "__main__":
    main()
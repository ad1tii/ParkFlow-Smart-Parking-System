from smart_parking import (
    TreeNode,
    BinaryTree,
    BinarySearchTree,
    Graph
)


def binary_tree_demo():
    print()
    print("=" * 65)
    print("PHASE 2 - BINARY TREE")
    print("=" * 65)

    print()
    print("We will create a binary tree with 7 values.")
    print("The values will be arranged level by level.")

    print()
    print("BINARY TREE - INPUT")
    print("-" * 65)

    values = []

    for i in range(7):
        value = input("Enter value " + str(i + 1) + ": ").strip()
        values.append(value)

    # Create the tree using the actual TreeNode class
    root = TreeNode(values[0])

    root.left = TreeNode(values[1])
    root.right = TreeNode(values[2])

    root.left.left = TreeNode(values[3])
    root.left.right = TreeNode(values[4])

    root.right.left = TreeNode(values[5])
    root.right.right = TreeNode(values[6])

    # Create the actual BinaryTree
    tree = BinaryTree(root)

    print()
    print("BINARY TREE CREATED SUCCESSFULLY.")

    print()
    print("BINARY TREE - INORDER TRAVERSAL")
    print("-" * 65)
    print(tree.inorder())

    print()
    print("BINARY TREE - PREORDER TRAVERSAL")
    print("-" * 65)
    print(tree.preorder())

    print()
    print("BINARY TREE - POSTORDER TRAVERSAL")
    print("-" * 65)
    print(tree.postorder())

    print()
    print("Binary Tree operations completed.")


def binary_search_tree_demo():
    print()
    print("=" * 65)
    print("PHASE 2 - BINARY SEARCH TREE")
    print("=" * 65)

    bst = BinarySearchTree()

    print()
    print("BINARY SEARCH TREE - INSERT")
    print("-" * 65)

    count = int(input("Enter number of values to insert: "))

    for i in range(count):
        value = int(input("Enter value " + str(i + 1) + ": "))
        bst.insert(value)
        print("INSERT successful:", value)

    print()
    print("BINARY SEARCH TREE - INORDER TRAVERSAL")
    print("-" * 65)
    print(bst.inorder())

    print()
    print("BST operations completed.")


def graph_demo():
    print()
    print("=" * 65)
    print("PHASE 2 - GRAPH")
    print("=" * 65)

    graph = Graph()

    print()
    print("GRAPH - ADD VERTICES")
    print("-" * 65)

    count = int(input("Enter number of vertices: "))

    vertices = []

    for i in range(count):
        vertex = input("Enter vertex " + str(i + 1) + ": ").strip()
        vertices.append(vertex)
        graph.add_vertex(vertex)
        print("VERTEX added:", vertex)

    print()
    print("GRAPH - ADD EDGES")
    print("-" * 65)

    edge_count = int(input("Enter number of edges: "))

    for i in range(edge_count):
        print()
        print("Edge", i + 1)

        source = input("Enter source vertex: ").strip()
        destination = input("Enter destination vertex: ").strip()

        graph.add_edge(source, destination)

        print("EDGE added:", source, "->", destination)

    print()
    print("GRAPH ADJACENCY LIST")
    print("-" * 65)

    for vertex in graph.adjacency:
        print(vertex, "->", graph.adjacency[vertex])

    print()
    print("GRAPH - BFS")
    print("-" * 65)

    start_vertex = input("Enter starting vertex for BFS: ").strip()
    bfs_result = graph.bfs(start_vertex)

    print("BFS Traversal:", bfs_result)

    print()
    print("GRAPH - DFS")
    print("-" * 65)

    start_vertex = input("Enter starting vertex for DFS: ").strip()
    dfs_result = graph.dfs(start_vertex)

    print("DFS Traversal:", dfs_result)

    print()
    print("Graph operations completed.")


def run_all():
    print()
    print("=" * 65)
    print("        PARKFLOW - PHASE 2")
    print("        COMPLETE VERIFICATION")
    print("=" * 65)

    binary_tree_demo()
    binary_search_tree_demo()
    graph_demo()

    print()
    print("=" * 65)
    print("        PHASE 2 STATUS: IMPLEMENTED")
    print("=" * 65)


def main():
    while True:
        print()
        print("=" * 65)
        print("        PARKFLOW - PHASE 2")
        print("        TERMINAL DEMONSTRATION")
        print("=" * 65)

        print()
        print("1. Binary Tree")
        print("2. Binary Search Tree")
        print("3. Graph")
        print("4. Run All Phase 2 Operations")
        print("5. Exit")

        print()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            binary_tree_demo()

        elif choice == "2":
            binary_search_tree_demo()

        elif choice == "3":
            graph_demo()

        elif choice == "4":
            run_all()

        elif choice == "5":
            print()
            print("Phase 2 demonstration ended.")
            break

        else:
            print()
            print("Invalid choice.")


if __name__ == "__main__":
    main()
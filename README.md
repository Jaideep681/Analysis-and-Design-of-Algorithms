Analysis and Design of Algorithms (DAA) is the core computer science discipline of crafting step-by-step problem-solving procedures and evaluating how efficiently they use time and memory as inputs grow.

1. Analysis of Algorithms

Before writing production code, you want to know how an algorithm behaves across best, average, and worst cases.
• Time & Space Complexity: Counting elementary operations and auxiliary memory relative to input size n.
• Asymptotic Notations: Big-O (O), Omega (Ω), Theta (Θ), and little-o/omega for describing growth rates.
• Recurrences & Amortized Analysis: Solving recursive cost equations (substitution, recursion trees, Master Theorem) and averaging costs over sequences of operations.

2. Core Design Paradigms

• Divide and Conquer: Split into independent subproblems, solve recursively, and combine—e.g., binary search, merge sort, quicksort.
• Dynamic Programming: Break overlapping subproblems down and cache/tabulate results—e.g., 0/1 knapsack, longest common subsequence, matrix chain multiplication.
• Greedy Algorithms: Lock in locally optimal choices when a global optimum follows—e.g., activity selection, Huffman coding, fractional knapsack.
• Backtracking & Branch and Bound: Search state spaces systematically while pruning branches that cannot beat current bounds.

3. Essential Data Structures & Graph Algorithms

• Trees, Heaps, Hashing & Disjoint Sets (Union-Find): Fast lookups, priority queues, and connectivity tracking.
• Traversals & Paths: BFS, DFS, topological sort, Dijkstra, Floyd-Warshall, and minimum spanning trees (Prim, Kruskal).

4. Tractability & Beyond

• Complexity Classes: P, NP, NP-complete, and NP-hard problems (knowing when exact polynomial-time solutions are unlikely).
• Approximation & Randomization: Trading exactness or determinism for speed and scalability.

import time
import random

def bubble_sort(A):
    """
    Optimized Bubble Sort with early-exit and operation counters.
    """
    n = len(A)
    comparisons = 0
    swaps = 0
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            comparisons += 1
            if A[j] > A[j+1]:
                A[j], A[j+1] = A[j+1], A[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
            
    return comparisons, swaps

def get_input_data(choice, n):
    if choice == '1':
        return "Best Case (Sorted)", list(range(n))
    elif choice == '2':
        return "Average Case (Random)", [random.randint(0, n*10) for _ in range(n)]
    elif choice == '3':
        return "Worst Case (Reverse)", list(range(n, 0, -1))
    else:
        return None, None

def main():
    print("--- Bubble Sort Complexity Evaluator ---")
    try:
        n = int(input("Enter input size (n): "))
        print("\nSelect Input Pattern:")
        print("1. Best Case (Already Sorted)")
        print("2. Average Case (Randomized)")
        print("3. Worst Case (Reverse Sorted)")
        choice = input("Enter choice (1-3): ")
        
        pattern_name, data = get_input_data(choice, n)
        
        if data is None:
            print("Invalid choice.")
            return

        print(f"\nRunning experiment for {pattern_name} where n = {n}...")
        
        # Measurement
        start_time = time.perf_counter()
        comp, swp = bubble_sort(data)
        end_time = time.perf_counter()
        
        # Results
        duration_ms = (end_time - start_time) * 1000
        
        print("-" * 40)
        print(f"Execution Time : {duration_ms:.4f} ms")
        print(f"Comparisons    : {comp}")
        print(f"Swaps          : {swp}")
        print("-" * 40)

    except ValueError:
        print("Please enter a valid integer for input size.")

if __name__ == "__main__":
    main()
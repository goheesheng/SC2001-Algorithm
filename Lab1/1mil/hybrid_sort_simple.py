import random
import time
import matplotlib.pyplot as plt
import numpy as np
from typing import List, Tuple

class ComparisonCounter:
    """Class to track the number of key comparisons across sorting algorithms."""
    
    def __init__(self):
        self.count = 0
    
    def reset(self):
        """Reset the comparison counter."""
        self.count = 0
    
    def increment(self):
        """Increment the comparison counter."""
        self.count += 1
    
    def get_count(self):
        """Get the current comparison count."""
        return self.count

# Global comparison counter
comparison_counter = ComparisonCounter()

def insertion_sort(arr: List[int]) -> List[int]:
    """
    Implementation of Insertion Sort with comparison tracking.
    
    Args:
        arr: List of integers to sort
        
    Returns:
        Sorted list of integers
    """
    arr = arr.copy()  # Create a copy to avoid modifying original
    n = len(arr)
    
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        
        # Move elements greater than key one position ahead
        while j >= 0:
            comparison_counter.increment()
            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break
        
        arr[j + 1] = key
    
    return arr

def merge(left: List[int], right: List[int]) -> List[int]:
    """
    Merge two sorted arrays with comparison tracking.
    
    Args:
        left: Left sorted subarray
        right: Right sorted subarray
        
    Returns:
        Merged sorted array
    """
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        comparison_counter.increment()
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

def merge_sort(arr: List[int]) -> List[int]:
    """
    Standard MergeSort implementation with comparison tracking.
    
    Args:
        arr: List of integers to sort
        
    Returns:
        Sorted list of integers
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def hybrid_sort(arr: List[int], threshold: int) -> List[int]:
    """
    Hybrid sorting algorithm combining MergeSort and Insertion Sort.
    
    Args:
        arr: List of integers to sort
        threshold: Size threshold to switch to insertion sort
        
    Returns:
        Sorted list of integers
    """
    if len(arr) <= threshold:
        return insertion_sort(arr)
    
    mid = len(arr) // 2
    left = hybrid_sort(arr[:mid], threshold)
    right = hybrid_sort(arr[mid:], threshold)
    
    return merge(left, right)

def generate_dataset(size: int, max_value: int = None) -> List[int]:
    """
    Generate a random dataset of given size.
    
    Args:
        size: Size of the dataset
        max_value: Maximum value for integers (defaults to size)
        
    Returns:
        List of random integers
    """
    if max_value is None:
        max_value = size
    
    return [random.randint(1, max_value) for _ in range(size)]

def measure_performance(sort_func, arr: List[int], *args) -> Tuple[int, float]:
    """
    Measure the performance of a sorting function.
    
    Args:
        sort_func: Sorting function to test
        arr: Array to sort
        *args: Additional arguments for the sorting function
        
    Returns:
        Tuple of (comparisons, runtime_in_seconds)
    """
    # Reset comparison counter
    comparison_counter.reset()
    
    # Create a copy of the array
    arr_copy = arr.copy()
    
    # Measure runtime
    start_time = time.time()
    sort_func(arr_copy, *args)
    end_time = time.time()
    
    runtime = end_time - start_time
    comparisons = comparison_counter.get_count()
    
    return comparisons, runtime

def experiment_fixed_threshold():
    """
    Experiment 1: Fix threshold S, vary input size n.
    """
    print("Experiment 1: Fixed threshold, varying input size")
    print("=" * 50)
    
    # Parameters (smaller sizes for testing)
    threshold = 50  # Fixed threshold
    sizes = [1000, 5000, 10000, 50000, 100000, 500000, 1000000]
    results = []
    
    for size in sizes:
        print(f"Testing size: {size:,}")
        
        # Generate dataset
        dataset = generate_dataset(size)
        
        # Test hybrid sort
        comparisons, runtime = measure_performance(hybrid_sort, dataset, threshold)
        
        results.append({
            'size': size,
            'comparisons': comparisons,
            'runtime': runtime
        })
        
        print(f"  Comparisons: {comparisons:,}")
        print(f"  Runtime: {runtime:.4f} seconds")
    
    # Plot results
    sizes_list = [r['size'] for r in results]
    comparisons_list = [r['comparisons'] for r in results]
    
    plt.figure(figsize=(12, 8))
    
    # Plot comparisons vs size
    plt.subplot(2, 1, 1)
    plt.plot(sizes_list, comparisons_list, 'bo-', label='Empirical')
    
    # Theoretical O(n log n) line for comparison
    theoretical = [size * np.log2(size) for size in sizes_list]
    # Scale to match empirical data
    scale_factor = comparisons_list[-1] / theoretical[-1]
    theoretical_scaled = [t * scale_factor for t in theoretical]
    plt.plot(sizes_list, theoretical_scaled, 'r--', label='Theoretical O(n log n)')
    
    plt.xlabel('Input Size (n)')
    plt.ylabel('Number of Comparisons')
    plt.title(f'Comparisons vs Input Size (Threshold S = {threshold})')
    plt.legend()
    plt.grid(True)
    plt.xscale('log')
    plt.yscale('log')
    
    # Plot runtime vs size
    plt.subplot(2, 1, 2)
    runtime_list = [r['runtime'] for r in results]
    plt.plot(sizes_list, runtime_list, 'go-')
    plt.xlabel('Input Size (n)')
    plt.ylabel('Runtime (seconds)')
    plt.title(f'Runtime vs Input Size (Threshold S = {threshold})')
    plt.grid(True)
    plt.xscale('log')
    plt.yscale('log')
    
    plt.tight_layout()
    plt.savefig('experiment1_fixed_threshold.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return results

def experiment_fixed_size():
    """
    Experiment 2: Fix input size n, vary threshold S.
    """
    print("\nExperiment 2: Fixed input size, varying threshold")
    print("=" * 50)
    
    # Parameters
    size = 100000  # Fixed size
    thresholds = [1, 5, 10, 20, 50, 100, 200, 500, 1000]
    results = []
    
    # Generate dataset once
    dataset = generate_dataset(size)
    print(f"Testing with size: {size:,}")
    
    for threshold in thresholds:
        print(f"Testing threshold: {threshold}")
        
        # Test hybrid sort
        comparisons, runtime = measure_performance(hybrid_sort, dataset, threshold)
        
        results.append({
            'threshold': threshold,
            'comparisons': comparisons,
            'runtime': runtime
        })
        
        print(f"  Comparisons: {comparisons:,}")
        print(f"  Runtime: {runtime:.4f} seconds")
    
    # Plot results
    thresholds_list = [r['threshold'] for r in results]
    comparisons_list = [r['comparisons'] for r in results]
    runtime_list = [r['runtime'] for r in results]
    
    plt.figure(figsize=(12, 8))
    
    # Plot comparisons vs threshold
    plt.subplot(2, 1, 1)
    plt.plot(thresholds_list, comparisons_list, 'bo-')
    plt.xlabel('Threshold (S)')
    plt.ylabel('Number of Comparisons')
    plt.title(f'Comparisons vs Threshold (Input Size n = {size:,})')
    plt.grid(True)
    plt.xscale('log')
    
    # Plot runtime vs threshold
    plt.subplot(2, 1, 2)
    plt.plot(thresholds_list, runtime_list, 'go-')
    plt.xlabel('Threshold (S)')
    plt.ylabel('Runtime (seconds)')
    plt.title(f'Runtime vs Threshold (Input Size n = {size:,})')
    plt.grid(True)
    plt.xscale('log')
    
    plt.tight_layout()
    plt.savefig('experiment2_fixed_size.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return results

def find_optimal_threshold():
    """
    Experiment 3: Find optimal threshold for different input sizes.
    """
    print("\nExperiment 3: Finding optimal threshold for different sizes")
    print("=" * 50)
    
    # Parameters (smaller sizes for testing)
    sizes = [10000, 50000, 100000, 500000, 1000000]
    thresholds = [1, 5, 10, 20, 50, 100, 200, 500, 1000]
    optimal_thresholds = []
    
    for size in sizes:
        print(f"\nTesting size: {size:,}")
        
        # Generate dataset
        dataset = generate_dataset(size)
        
        best_threshold = None
        best_comparisons = float('inf')
        best_runtime = float('inf')
        
        for threshold in thresholds:
            comparisons, runtime = measure_performance(hybrid_sort, dataset, threshold)
            
            if comparisons < best_comparisons:
                best_comparisons = comparisons
                best_threshold = threshold
                best_runtime = runtime
            
            print(f"  Threshold {threshold:3d}: {comparisons:8,} comparisons, {runtime:.4f}s")
        
        optimal_thresholds.append({
            'size': size,
            'optimal_threshold': best_threshold,
            'best_comparisons': best_comparisons,
            'best_runtime': best_runtime
        })
        
        print(f"  Optimal threshold: {best_threshold}")
        print(f"  Best comparisons: {best_comparisons:,}")
        print(f"  Best runtime: {best_runtime:.4f}s")
    
    # Plot optimal thresholds
    sizes_list = [ot['size'] for ot in optimal_thresholds]
    optimal_thresholds_list = [ot['optimal_threshold'] for ot in optimal_thresholds]
    
    plt.figure(figsize=(10, 6))
    plt.plot(sizes_list, optimal_thresholds_list, 'ro-', linewidth=2, markersize=8)
    plt.xlabel('Input Size (n)')
    plt.ylabel('Optimal Threshold (S)')
    plt.title('Optimal Threshold vs Input Size')
    plt.grid(True)
    plt.xscale('log')
    plt.yscale('log')
    
    # Add data labels
    for i, (size, threshold) in enumerate(zip(sizes_list, optimal_thresholds_list)):
        plt.annotate(f'{threshold}', (size, threshold), 
                    textcoords="offset points", xytext=(0,10), ha='center')
    
    plt.tight_layout()
    plt.savefig('experiment3_optimal_threshold.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return optimal_thresholds

def compare_with_original_mergesort():
    """
    Experiment 4: Compare hybrid algorithm with original MergeSort.
    """
    print("\nExperiment 4: Comparing Hybrid vs Original MergeSort")
    print("=" * 50)
    
    # Parameters (smaller size for testing)
    size = 1000000  # 1 million elements (instead of 10M)
    optimal_threshold = 50  # Based on previous experiments
    
    print(f"Testing with {size:,} elements")
    print(f"Using optimal threshold: {optimal_threshold}")
    
    # Generate large dataset
    print("Generating dataset...")
    dataset = generate_dataset(size)
    
    # Test hybrid sort
    print("Testing hybrid sort...")
    hybrid_comparisons, hybrid_runtime = measure_performance(hybrid_sort, dataset, optimal_threshold)
    
    # Test original merge sort
    print("Testing original merge sort...")
    merge_comparisons, merge_runtime = measure_performance(merge_sort, dataset)
    
    # Results
    print("\nResults:")
    print(f"{'Metric':<20} {'Hybrid':<15} {'Original':<15} {'Improvement':<15}")
    print("-" * 65)
    print(f"{'Comparisons':<20} {hybrid_comparisons:<15,} {merge_comparisons:<15,} {((merge_comparisons - hybrid_comparisons) / merge_comparisons * 100):<15.2f}%")
    print(f"{'Runtime (s)':<20} {hybrid_runtime:<15.4f} {merge_runtime:<15.4f} {((merge_runtime - hybrid_runtime) / merge_runtime * 100):<15.2f}%")
    
    # Plot comparison
    algorithms = ['Hybrid', 'Original']
    comparisons = [hybrid_comparisons, merge_comparisons]
    runtimes = [hybrid_runtime, merge_runtime]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Comparisons comparison
    bars1 = ax1.bar(algorithms, comparisons, color=['lightblue', 'lightcoral'])
    ax1.set_ylabel('Number of Comparisons')
    ax1.set_title('Comparisons: Hybrid vs Original MergeSort')
    ax1.grid(True, alpha=0.3)
    
    # Add value labels on bars
    for bar, value in zip(bars1, comparisons):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'{value:,}', ha='center', va='bottom')
    
    # Runtime comparison
    bars2 = ax2.bar(algorithms, runtimes, color=['lightgreen', 'lightcoral'])
    ax2.set_ylabel('Runtime (seconds)')
    ax2.set_title('Runtime: Hybrid vs Original MergeSort')
    ax2.grid(True, alpha=0.3)
    
    # Add value labels on bars
    for bar, value in zip(bars2, runtimes):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'{value:.4f}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('experiment4_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return {
        'hybrid_comparisons': hybrid_comparisons,
        'hybrid_runtime': hybrid_runtime,
        'merge_comparisons': merge_comparisons,
        'merge_runtime': merge_runtime
    }

def test_small_arrays():
    """
    Test the algorithms with small arrays to verify correctness.
    """
    print("Testing with small arrays...")
    
    test_cases = [
        [5, 2, 4, 6, 1, 3],
        [1],
        [2, 1],
        [3, 3, 3],
        [9, 8, 7, 6, 5, 4, 3, 2, 1]
    ]
    
    for i, test_case in enumerate(test_cases):
        print(f"\nTest case {i+1}: {test_case}")
        
        # Test all three algorithms
        comparison_counter.reset()
        hybrid_result = hybrid_sort(test_case.copy(), 3)
        
        comparison_counter.reset()
        merge_result = merge_sort(test_case.copy())
        
        comparison_counter.reset()
        insertion_result = insertion_sort(test_case.copy())
        
        expected = sorted(test_case)
        
        print(f"  Expected: {expected}")
        print(f"  Hybrid:   {hybrid_result}")
        print(f"  Merge:    {merge_result}")
        print(f"  Insertion: {insertion_result}")
        
        assert hybrid_result == expected, f"Hybrid sort failed for {test_case}"
        assert merge_result == expected, f"Merge sort failed for {test_case}"
        assert insertion_result == expected, f"Insertion sort failed for {test_case}"
        
        print("  ✓ All algorithms correct!")

def main():
    """
    Main function to run all experiments.
    """
    print("SC2001/CE2101/CZ2101 Algorithm Design and Analysis")
    print("Project 1: Integration of Mergesort & Insertion Sort")
    print("=" * 60)
    
    # Test with small arrays first
    test_small_arrays()
    
    # Run all experiments
    print("\n" + "="*60)
    print("RUNNING EXPERIMENTS")
    print("="*60)
    
    # Experiment 1: Fixed threshold, varying size
    exp1_results = experiment_fixed_threshold()
    
    # Experiment 2: Fixed size, varying threshold
    exp2_results = experiment_fixed_size()
    
    # Experiment 3: Find optimal threshold
    exp3_results = find_optimal_threshold()
    
    # Experiment 4: Compare with original mergesort
    exp4_results = compare_with_original_mergesort()
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print("All experiments completed successfully!")
    print("Generated plots:")
    print("- experiment1_fixed_threshold.png")
    print("- experiment2_fixed_size.png") 
    print("- experiment3_optimal_threshold.png")
    print("- experiment4_comparison.png")

if __name__ == "__main__":
    main() 
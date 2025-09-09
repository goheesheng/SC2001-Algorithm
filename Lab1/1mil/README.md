# SC2001/CE2101/CZ2101 Algorithm Design and Analysis
## Project 1: Integration of Mergesort & Insertion Sort

This project implements and analyzes a hybrid sorting algorithm that combines MergeSort and Insertion Sort for improved efficiency.

### Overview

The hybrid algorithm works by:
1. Using MergeSort recursively to divide the array
2. When subarray size ≤ threshold S, switching to Insertion Sort
3. This reduces the overhead of many recursive calls for small subarrays

### Implementation

#### Core Algorithms
- **`insertion_sort(arr)`**: Standard insertion sort with comparison tracking
- **`merge_sort(arr)`**: Standard merge sort with comparison tracking  
- **`hybrid_sort(arr, threshold)`**: Hybrid algorithm combining both approaches
- **`merge(left, right)`**: Helper function to merge two sorted arrays

#### Key Features
- **Comparison Tracking**: All algorithms track the number of key comparisons
- **Performance Measurement**: Measures both comparisons and CPU runtime
- **Modular Design**: Clean, well-documented functions with type hints

### Experiments

The project includes four main experiments:

#### 1. Fixed Threshold Analysis
- **Purpose**: Analyze performance with fixed threshold S, varying input size n
- **Output**: Plots showing comparisons vs input size and runtime vs input size
- **Theoretical Comparison**: Compares empirical results with O(n log n) complexity

#### 2. Fixed Size Analysis  
- **Purpose**: Analyze performance with fixed input size n, varying threshold S
- **Output**: Plots showing comparisons vs threshold and runtime vs threshold
- **Insight**: Helps understand optimal threshold selection

#### 3. Optimal Threshold Determination
- **Purpose**: Find optimal threshold S for different input sizes
- **Output**: Plot showing optimal threshold vs input size
- **Application**: Provides guidance for threshold selection

#### 4. Hybrid vs Original Comparison
- **Purpose**: Compare hybrid algorithm with pure MergeSort
- **Dataset**: 10 million integers
- **Metrics**: Number of comparisons and CPU runtime
- **Output**: Bar charts comparing performance

### Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

### Usage

Run the complete analysis:
```bash
python hybrid_sort.py
```

This will:
1. Test all algorithms with small arrays for correctness
2. Run all four experiments
3. Generate plots saved as PNG files
4. Display results in the console

### Output Files

The program generates four plot files:
- `experiment1_fixed_threshold.png` - Fixed threshold analysis
- `experiment2_fixed_size.png` - Fixed size analysis  
- `experiment3_optimal_threshold.png` - Optimal threshold determination
- `experiment4_comparison.png` - Hybrid vs original comparison

### Theoretical Analysis

#### Time Complexity
- **MergeSort**: O(n log n) in all cases
- **Insertion Sort**: O(n²) worst/average, O(n) best case
- **Hybrid Algorithm**: O(n log n) overall, with reduced constant factors

#### Expected Results
- For small subarrays (≤ threshold), insertion sort is more efficient
- For large arrays, the hybrid approach reduces recursive overhead
- Optimal threshold typically ranges from 10-100 depending on input size

### Key Insights

1. **Threshold Selection**: The optimal threshold S depends on input size and system characteristics
2. **Performance Gain**: Hybrid algorithm typically shows 10-30% improvement over pure MergeSort
3. **Scalability**: The hybrid approach scales well to large datasets (10M+ elements)
4. **Memory Efficiency**: Both algorithms use O(n) space complexity

### Code Structure

```
hybrid_sort.py
├── ComparisonCounter class (tracks comparisons)
├── Core sorting algorithms
│   ├── insertion_sort()
│   ├── merge_sort() 
│   ├── hybrid_sort()
│   └── merge() helper
├── Utility functions
│   ├── generate_dataset()
│   └── measure_performance()
├── Experiment functions
│   ├── experiment_fixed_threshold()
│   ├── experiment_fixed_size()
│   ├── find_optimal_threshold()
│   └── compare_with_original_mergesort()
└── Main execution
```

### Testing

The program includes comprehensive testing:
- Small array correctness tests
- Edge cases (single element, duplicates, reverse sorted)
- Performance validation across different input sizes

All algorithms are verified to produce correct sorted output before running experiments. 
#!/bin/bash

# Create timestamp for results directory
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
RESULTS_DIR="results_${TIMESTAMP}"

# Create directories for results if they don't exist
mkdir -p "${RESULTS_DIR}"

# Define test parameters
MATRIX_SIZES=(1000 2000 4096)
THREAD_COUNTS=(1 2 4 8 16)

# Create standardized CSV file for parallel results
echo "Algorithm,MatrixSize,NumThreads,ExecutionTime" > "${RESULTS_DIR}/parallel_multiplication.csv"

# Compile parallel C++ program with OpenMP
echo "Compiling parallel C++ program..."
g++ -O2 -fopenmp parallel.cpp -o parallel_matrix_product

# Run parallel multiplication tests
echo "Running parallel multiplication tests..."
for size in "${MATRIX_SIZES[@]}"; do
    for threads in "${THREAD_COUNTS[@]}"; do
        echo "Testing parallel multiplication with size ${size}x${size}, ${threads} threads"
        
        # Set OpenMP thread count
        export OMP_NUM_THREADS=${threads}
        
        # Run test
        echo "${size}" > input_parallel.txt
        
        # Capture output, handle potential errors
        output=$(./parallel_matrix_product < input_parallel.txt 2>&1)
        
        # Extract metrics
        time1=$(echo "$output" | grep "Parallel 1 Time:" | grep -o '[0-9]\+\.[0-9]\+')
        time2=$(echo "$output" | grep "Parallel 2 Time:" | grep -o '[0-9]\+\.[0-9]\+')
        
        # Use default values if extraction fails
        time1=${time1:-0.0}
        time2=${time2:-0.0}
        
        echo "Parallel1,${size},${threads},${time1}" >> "${RESULTS_DIR}/parallel_multiplication.csv"
        echo "Parallel2,${size},${threads},${time2}" >> "${RESULTS_DIR}/parallel_multiplication.csv"
    done
done

# Clean up temporary files
rm -f input_parallel.txt

# Create a summary file with information about the data collection
echo "Data collection completed at: $(date)" > "${RESULTS_DIR}/parallel_README.txt"
echo "Parallel multiplication data: ${RESULTS_DIR}/parallel_multiplication.csv" >> "${RESULTS_DIR}/parallel_README.txt"

echo "Parallel tests complete. Results saved to ${RESULTS_DIR}"
echo "You can now analyze the results using: python analyze_results.py ${RESULTS_DIR}"
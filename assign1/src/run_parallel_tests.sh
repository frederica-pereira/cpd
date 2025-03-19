#!/bin/bash

# Create timestamp for results directory
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
RESULTS_DIR="results_${TIMESTAMP}"

# Create directories for results if they don't exist
mkdir -p "${RESULTS_DIR}"

# Define test parameters
MATRIX_SIZES=(1000 2000 4096)
THREAD_COUNTS=(1 2 4 8 16)

# Create CSV file for parallel results
echo "TestType,MatrixSize,NumThreads,ExecutionTime" > "${RESULTS_DIR}/parallel_multiplication.csv"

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
        
        # Run test for Parallel1
        echo "${size}" > input_parallel.txt
        output=$(./parallel_matrix_product < input_parallel.txt)
        
        # Extract metrics
        time1=$(echo "$output" | grep "Parallel 1 Time:" | grep -o '[0-9]\+\.[0-9]\+')
        time2=$(echo "$output" | grep "Parallel 2 Time:" | grep -o '[0-9]\+\.[0-9]\+')
        
        echo "Parallel1,${size},${threads},${time1}" >> "${RESULTS_DIR}/parallel_multiplication.csv"
        echo "Parallel2,${size},${threads},${time2}" >> "${RESULTS_DIR}/parallel_multiplication.csv"
    done
done

# Add parallel data to the combined results file
echo "Appending parallel data to combined results..."
if [ -f "${RESULTS_DIR}/all_results.csv" ]; then
    # If all_results.csv already exists, append to it
    while IFS="," read -r test_type size threads time; do
        if [[ "$test_type" != "TestType" ]]; then  # Skip header
            echo "C++,${test_type},${size},N/A,${threads},${time},0,0" >> "${RESULTS_DIR}/all_results.csv"
        fi
    done < "${RESULTS_DIR}/parallel_multiplication.csv"
else
    # Create all_results.csv if it doesn't exist
    echo "Language,TestType,MatrixSize,BlockSize,NumThreads,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/all_results.csv"
    while IFS="," read -r test_type size threads time; do
        if [[ "$test_type" != "TestType" ]]; then  # Skip header
            echo "C++,${test_type},${size},N/A,${threads},${time},0,0" >> "${RESULTS_DIR}/all_results.csv"
        fi
    done < "${RESULTS_DIR}/parallel_multiplication.csv"
fi

# Clean up temporary files
rm -f input_parallel.txt

echo "Parallel tests complete. Results saved to ${RESULTS_DIR}"
echo "You can now analyze the results using: python analyze_results.py ${RESULTS_DIR}"

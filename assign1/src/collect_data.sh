#!/bin/bash

# Create timestamp for results directory
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
RESULTS_DIR="results_${TIMESTAMP}"

# Create directories for results
mkdir -p "${RESULTS_DIR}/cpp"
mkdir -p "${RESULTS_DIR}/java"

# Define test parameters
SMALL_SIZES=(600 1000 1400 1800 2200 2600 3000)
LARGE_SIZES=(4096 6144 8192 10240)
BLOCK_SIZES=(128 256 512)
THREAD_COUNTS=(1 2 4 8 16)

# Create CSV headers
echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/cpp/standard_multiplication.csv"
echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/cpp/line_multiplication.csv"
echo "TestType,MatrixSize,BlockSize,ExecutionTime" > "${RESULTS_DIR}/cpp/block_multiplication.csv"
echo "TestType,MatrixSize,NumThreads,ExecutionTime" > "${RESULTS_DIR}/cpp/parallel_multiplication.csv"

echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/java/standard_multiplication.csv"
echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/java/line_multiplication.csv"

# Compile C++ programs
echo "Compiling C++ programs..."
clang++ -O2 -o matrix_product MatrixProduct.cpp
clang++ -O2 -fopenmp -o parallel_matrix parallel.cpp

# Compile Java program
echo "Compiling Java program..."
javac MatrixProduct.java

# Function to extract execution time from output
extract_time() {
    grep "Time:" "$1" | grep -o '[0-9]\+\.[0-9]\+' | head -1
}

# Run C++ Standard and Line multiplication tests for small matrices
echo "Running C++ tests for small matrices..."
for size in "${SMALL_SIZES[@]}"; do
    echo "Testing matrix size: ${size}x${size}"
    
    # Standard multiplication
    echo "1" > cpp_input.txt
    echo "${size}" >> cpp_input.txt
    echo "0" >> cpp_input.txt
    
    ./matrix_product < cpp_input.txt > cpp_output.txt
    time=$(extract_time cpp_output.txt)
    echo "Standard,${size},${time}" >> "${RESULTS_DIR}/cpp/standard_multiplication.csv"
    
    # Line multiplication
    echo "2" > cpp_input.txt
    echo "${size}" >> cpp_input.txt
    echo "0" >> cpp_input.txt
    
    ./matrix_product < cpp_input.txt > cpp_output.txt
    time=$(extract_time cpp_output.txt)
    echo "Line,${size},${time}" >> "${RESULTS_DIR}/cpp/line_multiplication.csv"
done

# Run Java Standard and Line multiplication tests for small matrices
echo "Running Java tests for small matrices..."
for size in "${SMALL_SIZES[@]}"; do
    echo "Testing matrix size: ${size}x${size}"
    
    # Standard multiplication
    echo "1" > java_input.txt
    echo "${size}" >> java_input.txt
    echo "0" >> java_input.txt
    
    java MatrixMultiplication < java_input.txt > java_output.txt
    time=$(extract_time java_output.txt)
    echo "Standard,${size},${time}" >> "${RESULTS_DIR}/java/standard_multiplication.csv"
    
    # Line multiplication
    echo "2" > java_input.txt
    echo "${size}" >> java_input.txt
    echo "0" >> java_input.txt
    
    java MatrixMultiplication < java_input.txt > java_output.txt
    time=$(extract_time java_output.txt)
    echo "Line,${size},${time}" >> "${RESULTS_DIR}/java/line_multiplication.csv"
done

# Run C++ Line multiplication tests for large matrices
echo "Running C++ Line multiplication tests for large matrices..."
for size in "${LARGE_SIZES[@]}"; do
    echo "Testing matrix size: ${size}x${size}"
    
    # Line multiplication
    echo "2" > cpp_input.txt
    echo "${size}" >> cpp_input.txt
    echo "0" >> cpp_input.txt
    
    ./matrix_product < cpp_input.txt > cpp_output.txt
    time=$(extract_time cpp_output.txt)
    echo "Line,${size},${time}" >> "${RESULTS_DIR}/cpp/line_multiplication.csv"
done

# Run C++ Block multiplication tests for large matrices
echo "Running C++ Block multiplication tests for large matrices..."
for size in "${LARGE_SIZES[@]}"; do
    for block_size in "${BLOCK_SIZES[@]}"; do
        echo "Testing matrix size: ${size}x${size}, block size: ${block_size}"
        
        # Block multiplication
        echo "3" > cpp_input.txt
        echo "${size}" >> cpp_input.txt
        echo "${block_size}" >> cpp_input.txt
        echo "0" >> cpp_input.txt
        
        ./matrix_product < cpp_input.txt > cpp_output.txt
        time=$(extract_time cpp_output.txt)
        echo "Block,${size},${block_size},${time}" >> "${RESULTS_DIR}/cpp/block_multiplication.csv"
    done
done

# Run parallel tests
echo "Running parallel tests..."
# Subset of matrix sizes for parallel tests to save time
PARALLEL_SIZES=(1000 2000 4096)

for size in "${PARALLEL_SIZES[@]}"; do
    for threads in "${THREAD_COUNTS[@]}"; do
        echo "Testing parallel versions with matrix size: ${size}x${size}, threads: ${threads}"
        
        # Set OpenMP threads
        export OMP_NUM_THREADS=$threads
        
        # Run parallel program
        echo "${size}" > parallel_input.txt
        
        ./parallel_matrix < parallel_input.txt > parallel_output.txt
        
        # Extract times for both versions
        time1=$(grep "Parallel 1 Time:" parallel_output.txt | grep -o '[0-9]\+\.[0-9]\+')
        time2=$(grep "Parallel 2 Time:" parallel_output.txt | grep -o '[0-9]\+\.[0-9]\+')
        
        echo "Parallel1,${size},${threads},${time1}" >> "${RESULTS_DIR}/cpp/parallel_multiplication.csv"
        echo "Parallel2,${size},${threads},${time2}" >> "${RESULTS_DIR}/cpp/parallel_multiplication.csv"
    done
done

# Create combined CSV file
echo "Creating combined CSV file..."
echo "Language,TestType,MatrixSize,BlockSize,NumThreads,ExecutionTime" > "${RESULTS_DIR}/all_results.csv"

# Add C++ standard data
while IFS="," read -r test_type size time; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "C++,${test_type},${size},N/A,1,${time}" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/cpp/standard_multiplication.csv"

# Add C++ line data
while IFS="," read -r test_type size time; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "C++,${test_type},${size},N/A,1,${time}" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/cpp/line_multiplication.csv"

# Add C++ block data
while IFS="," read -r test_type size block_size time; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "C++,${test_type},${size},${block_size},1,${time}" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/cpp/block_multiplication.csv"

# Add C++ parallel data
while IFS="," read -r test_type size threads time; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "C++,${test_type},${size},N/A,${threads},${time}" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/cpp/parallel_multiplication.csv"

# Add Java standard data
while IFS="," read -r test_type size time; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "Java,${test_type},${size},N/A,1,${time}" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/java/standard_multiplication.csv"

# Add Java line data
while IFS="," read -r test_type size time; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "Java,${test_type},${size},N/A,1,${time}" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/java/line_multiplication.csv"

# Clean up temporary files
rm -f cpp_input.txt cpp_output.txt java_input.txt java_output.txt parallel_input.txt parallel_output.txt

echo "Data collection complete. Results saved to ${RESULTS_DIR}"
echo "You can now analyze the results using: python analyze_results.py ${RESULTS_DIR}"
#!/bin/bash

# Create timestamp for results directory
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
RESULTS_DIR="results_${TIMESTAMP}"

# Create directories for results
mkdir -p "${RESULTS_DIR}"

# Define test parameters
SMALL_SIZES=(600 1000 1400 1800 2200 2600 3000)
LARGE_SIZES=(4096 6144 8192 10240)
BLOCK_SIZES=(128 256 512)

# Create standardized CSV files with consistent headers
echo "MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/standard_multiplication.csv"
echo "MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/line_multiplication.csv"
echo "MatrixSize,BlockSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/block_multiplication.csv"
echo "MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/java_standard_multiplication.csv"
echo "MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/java_line_multiplication.csv"

# Compile C++ program
echo "Compiling C++ program..."
g++ -O2 MatrixProduct.cpp -o matrix_product -lpapi

# Run standard multiplication tests
echo "Running standard multiplication tests..."
for size in "${SMALL_SIZES[@]}"; do
    echo "Testing standard multiplication with size ${size}x${size}"
    
    # Run test
    echo "1" > input.txt
    echo "${size}" >> input.txt
    echo "0" >> input.txt
    
    output=$(./matrix_product < input.txt)
    
    # Extract metrics
    time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
    l1_dcm=$(echo "$output" | grep "L1 DCM:" | grep -o '[0-9]\+')
    l2_dcm=$(echo "$output" | grep "L2 DCM:" | grep -o '[0-9]\+')
    
    # Use default values if extraction fails
    time=${time:-0.0}
    l1_dcm=${l1_dcm:-0}
    l2_dcm=${l2_dcm:-0}
    
    echo "${size},${time},${l1_dcm},${l2_dcm}" >> "${RESULTS_DIR}/standard_multiplication.csv"
done

# Run line multiplication tests
echo "Running line multiplication tests..."
for size in "${SMALL_SIZES[@]}" "${LARGE_SIZES[@]}"; do
    echo "Testing line multiplication with size ${size}x${size}"
    
    # Run test
    echo "2" > input.txt
    echo "${size}" >> input.txt
    echo "0" >> input.txt
    
    output=$(./matrix_product < input.txt)
    
    # Extract metrics
    time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
    l1_dcm=$(echo "$output" | grep "L1 DCM:" | grep -o '[0-9]\+')
    l2_dcm=$(echo "$output" | grep "L2 DCM:" | grep -o '[0-9]\+')
    
    # Use default values if extraction fails
    time=${time:-0.0}
    l1_dcm=${l1_dcm:-0}
    l2_dcm=${l2_dcm:-0}
    
    echo "${size},${time},${l1_dcm},${l2_dcm}" >> "${RESULTS_DIR}/line_multiplication.csv"
done

# Run block multiplication tests
echo "Running block multiplication tests..."
for size in "${LARGE_SIZES[@]}"; do
    for block_size in "${BLOCK_SIZES[@]}"; do
        echo "Testing block multiplication with size ${size}x${size}, block size ${block_size}"
        
        # Run test
        echo "3" > input.txt
        echo "${size}" >> input.txt
        echo "${block_size}" >> input.txt
        echo "0" >> input.txt
        
        output=$(./matrix_product < input.txt)
        
        # Extract metrics
        time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
        l1_dcm=$(echo "$output" | grep "L1 DCM:" | grep -o '[0-9]\+')
        l2_dcm=$(echo "$output" | grep "L2 DCM:" | grep -o '[0-9]\+')
        
        # Use default values if extraction fails
        time=${time:-0.0}
        l1_dcm=${l1_dcm:-0}
        l2_dcm=${l2_dcm:-0}
        
        echo "${size},${block_size},${time},${l1_dcm},${l2_dcm}" >> "${RESULTS_DIR}/block_multiplication.csv"
    done
done

# Compile Java program
echo "Compiling Java program..."
javac MatrixProduct.java

# Run Java standard multiplication tests
echo "Running Java standard multiplication tests..."
for size in "${SMALL_SIZES[@]}"; do
    echo "Testing Java standard multiplication with size ${size}x${size}"
    
    # Run test
    echo "1" > input.txt
    echo "${size}" >> input.txt
    echo "0" >> input.txt
    
    # Determine the Java class name from the file (adjust for your actual class name)
    class_name=$(grep -o "public class [A-Za-z0-9]\+" MatrixProduct.java | cut -d' ' -f3)
    
    # Fall back to a default if class name can't be determined
    class_name=${class_name:-MatrixMultiplication}
    
    output=$(java $class_name < input.txt)
    
    # Extract metrics
    time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
    
    # Use default values if extraction fails
    time=${time:-0.0}
    
    echo "${size},${time},0,0" >> "${RESULTS_DIR}/java_standard_multiplication.csv"
done

# Run Java line multiplication tests
echo "Running Java line multiplication tests..."
for size in "${SMALL_SIZES[@]}"; do
    echo "Testing Java line multiplication with size ${size}x${size}"
    
    # Run test
    echo "2" > input.txt
    echo "${size}" >> input.txt
    echo "0" >> input.txt
    
    # Determine the Java class name from the file
    class_name=$(grep -o "public class [A-Za-z0-9]\+" MatrixProduct.java | cut -d' ' -f3)
    
    # Fall back to a default if class name can't be determined
    class_name=${class_name:-MatrixMultiplication}
    
    output=$(java $class_name < input.txt)
    
    # Extract metrics
    time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
    
    # Use default values if extraction fails
    time=${time:-0.0}
    
    echo "${size},${time},0,0" >> "${RESULTS_DIR}/java_line_multiplication.csv"
done

# Clean up temporary files
rm -f input.txt

# Create a summary file with information about the data collection
echo "Data collection completed at: $(date)" > "${RESULTS_DIR}/README.txt"
echo "Standard multiplication data: ${RESULTS_DIR}/standard_multiplication.csv" >> "${RESULTS_DIR}/README.txt"
echo "Line multiplication data: ${RESULTS_DIR}/line_multiplication.csv" >> "${RESULTS_DIR}/README.txt"
echo "Block multiplication data: ${RESULTS_DIR}/block_multiplication.csv" >> "${RESULTS_DIR}/README.txt"
echo "Java standard multiplication data: ${RESULTS_DIR}/java_standard_multiplication.csv" >> "${RESULTS_DIR}/README.txt"
echo "Java line multiplication data: ${RESULTS_DIR}/java_line_multiplication.csv" >> "${RESULTS_DIR}/README.txt"

echo "Data collection complete. Results saved to ${RESULTS_DIR}"
echo "You can now analyze the results using: python analyze_results.py ${RESULTS_DIR}"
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

# Create CSV files
echo "TestType,MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/standard_multiplication.csv"
echo "TestType,MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/line_multiplication.csv"
echo "TestType,MatrixSize,BlockSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/block_multiplication.csv"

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
    
    echo "Standard,${size},${time},${l1_dcm},${l2_dcm}" >> "${RESULTS_DIR}/standard_multiplication.csv"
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
    
    echo "Line,${size},${time},${l1_dcm},${l2_dcm}" >> "${RESULTS_DIR}/line_multiplication.csv"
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
        
        echo "Block,${size},${block_size},${time},${l1_dcm},${l2_dcm}" >> "${RESULTS_DIR}/block_multiplication.csv"
    done
done

# Compile Java program
echo "Compiling Java program..."
javac MatrixProduct.java

# Create CSV files for Java
echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/java_standard_multiplication.csv"
echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/java_line_multiplication.csv"

# Run Java standard multiplication tests
echo "Running Java standard multiplication tests..."
for size in "${SMALL_SIZES[@]}"; do
    echo "Testing Java standard multiplication with size ${size}x${size}"
    
    # Run test
    echo "1" > input.txt
    echo "${size}" >> input.txt
    echo "0" >> input.txt
    
    # Determine the Java class name from the file
    class_name=$(grep -o "public class [A-Za-z0-9]\+" MatrixProduct.java | cut -d' ' -f3)
    
    output=$(java $class_name < input.txt)
    
    # Extract metrics
    time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
    
    echo "Standard,${size},${time}" >> "${RESULTS_DIR}/java_standard_multiplication.csv"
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
    
    output=$(java $class_name < input.txt)
    
    # Extract metrics
    time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
    
    echo "Line,${size},${time}" >> "${RESULTS_DIR}/java_line_multiplication.csv"
done

# Create combined CSV file
echo "Creating combined CSV file..."
echo "Language,TestType,MatrixSize,BlockSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/all_results.csv"

# Add C++ standard data
while IFS="," read -r test_type size time l1_dcm l2_dcm; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "C++,${test_type},${size},-1,${time},${l1_dcm},${l2_dcm}" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/standard_multiplication.csv"

# Add C++ line data
while IFS="," read -r test_type size time l1_dcm l2_dcm; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "C++,${test_type},${size},-1,${time},${l1_dcm},${l2_dcm}" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/line_multiplication.csv"

# Add C++ block data
while IFS="," read -r test_type size block_size time l1_dcm l2_dcm; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "C++,${test_type},${size},${block_size},${time},${l1_dcm},${l2_dcm}" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/block_multiplication.csv"

# Add Java standard data
while IFS="," read -r test_type size time; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "Java,${test_type},${size},-1,${time},0,0" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/java_standard_multiplication.csv"

# Add Java line data
while IFS="," read -r test_type size time; do
    if [[ "$test_type" != "TestType" ]]; then  # Skip header
        echo "Java,${test_type},${size},-1,${time},0,0" >> "${RESULTS_DIR}/all_results.csv"
    fi
done < "${RESULTS_DIR}/java_line_multiplication.csv"

# Clean up temporary files
rm -f input.txt

echo "Data collection complete. Results saved to ${RESULTS_DIR}"
echo "You can now analyze the results using: python analyze_results.py ${RESULTS_DIR}"
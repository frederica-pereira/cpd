#!/bin/bash

# Create results folder with timestamp
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
RESULTS_DIR="java_results_${TIMESTAMP}"
mkdir -p "${RESULTS_DIR}"

# Matrix sizes for testing
SIZES=(600 1000 1400 1800 2200 2600 3000)

# Output CSVs
echo "MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/java_standard_multiplication.csv"
echo "MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/java_line_multiplication.csv"

# Compile the Java file
javac MatrixProduct.java
CLASSNAME=$(grep -o "public class [A-Za-z0-9]\+" MatrixProduct.java | cut -d' ' -f3)
CLASSNAME=${CLASSNAME:-MatrixMultiplication}

# Run tests
echo "Running Java tests..."
for size in "${SIZES[@]}"; do
    echo "Standard Java Multiplication - ${size}x${size}"
    output=$(java "$CLASSNAME" 1 "$size")
    time=$(echo "$output" | grep "Time:" | grep -oP '[0-9]+\.[0-9]+')
    echo "${size},${time:-0.0},0,0" >> "${RESULTS_DIR}/java_standard_multiplication.csv"

    echo "Line-by-Line Java Multiplication - ${size}x${size}"
    output=$(java "$CLASSNAME" 2 "$size")
    time=$(echo "$output" | grep "Time:" | grep -oP '[0-9]+\.[0-9]+')
    echo "${size},${time:-0.0},0,0" >> "${RESULTS_DIR}/java_line_multiplication.csv"
done

echo "✅ Java tests completed! Results saved in: ${RESULTS_DIR}"

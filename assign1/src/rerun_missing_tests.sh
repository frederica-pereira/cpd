#Kika
#!/bin/bash

# Create timestamp for results directory
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
RESULTS_DIR="rerun_results_${TIMESTAMP}"
mkdir -p "${RESULTS_DIR}"

# Matrix sizes to test
SIZES=(600 1000 1400 1800 2200 2600 3000)

# ============================
# RE-RUN: C++ Standard Tests
# ============================
echo "MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/standard_multiplication.csv"

# Compile C++ file
g++ -O2 MatrixProduct.cpp -o matrix_product -lpapi

echo "Running C++ Standard Multiplication..."
for size in "${SIZES[@]}"; do
    echo "1" > input.txt
    echo "${size}" >> input.txt
    echo "0" >> input.txt

    output=$(./matrix_product < input.txt)

    time=$(echo "$output" | grep "Time:" | head -n 1 | grep -oP '[0-9]+\.[0-9]+')
    l1=$(echo "$output" | grep "L1 DCM:" | grep -oP 'L1 DCM:\s*\K[0-9]+')
    l2=$(echo "$output" | grep "L2 DCM:" | grep -oP 'L2 DCM:\s*\K[0-9]+')

    time=${time:-0.0}
    l1=${l1:-0}
    l2=${l2:-0}

    echo "${size},${time},${l1},${l2}" >> "${RESULTS_DIR}/standard_multiplication.csv"
done

# ============================
# RE-RUN: Java Tests
# ============================

echo "MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/java_standard_multiplication.csv"
echo "MatrixSize,ExecutionTime,L1_DCM,L2_DCM" > "${RESULTS_DIR}/java_line_multiplication.csv"

# Compile Java program
javac MatrixProduct.java
CLASSNAME=$(grep -o "public class [A-Za-z0-9]\+" MatrixProduct.java | cut -d' ' -f3)
CLASSNAME=${CLASSNAME:-MatrixMultiplication}

echo "Running Java Standard and Line Multiplication..."
for size in "${SIZES[@]}"; do
    # Standard
    echo -e "1\n${size}\n0" > input.txt
    output=$(java "$CLASSNAME" < input.txt)
    time=$(echo "$output" | grep "Time:" | head -n 1 | grep -oP '[0-9]+\.[0-9]+')
    time=${time:-0.0}
    echo "${size},${time},0,0" >> "${RESULTS_DIR}/java_standard_multiplication.csv"

    # Line-by-Line
    echo -e "2\n${size}\n0" > input.txt
    output=$(java "$CLASSNAME" < input.txt)
    time=$(echo "$output" | grep "Time:" | head -n 1 | grep -oP '[0-9]+\.[0-9]+')
    time=${time:-0.0}
    echo "${size},${time},0,0" >> "${RESULTS_DIR}/java_line_multiplication.csv"
done

# Cleanup
rm -f input.txt

echo "Missing tests complete. Files saved to ${RESULTS_DIR}"

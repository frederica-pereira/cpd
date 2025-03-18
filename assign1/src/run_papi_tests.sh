#!/bin/bash

# Create results directory
RESULTS_DIR="results_papi"
mkdir -p ${RESULTS_DIR}

# CSV header
echo "TestType,MatrixSize,BlockSize,ExecutionTime,L1_DCM,L2_DCM" > ${RESULTS_DIR}/matrix_results.csv

# Run standard multiplication tests
for size in 600 1000 1400 1800 2200 2600 3000; do
    # Standard multiplication - option 1
    echo "1" > input.txt
    echo "${size}" >> input.txt
    echo "0" >> input.txt
    
    output=$(./matrix_product < input.txt)
    
    # Extract metrics
    time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
    l1_dcm=$(echo "$output" | grep "L1 DCM:" | grep -o '[0-9]\+')
    l2_dcm=$(echo "$output" | grep "L2 DCM:" | grep -o '[0-9]\+')
    
    echo "Standard,${size},0,${time},${l1_dcm},${l2_dcm}" >> ${RESULTS_DIR}/matrix_results.csv
done

# Run line multiplication tests
for size in 600 1000 1400 1800 2200 2600 3000 4096 6144 8192 10240; do
    # Line multiplication - option 2
    echo "2" > input.txt
    echo "${size}" >> input.txt
    echo "0" >> input.txt
    
    output=$(./matrix_product < input.txt)
    
    time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
    l1_dcm=$(echo "$output" | grep "L1 DCM:" | grep -o '[0-9]\+')
    l2_dcm=$(echo "$output" | grep "L2 DCM:" | grep -o '[0-9]\+')
    
    echo "Line,${size},0,${time},${l1_dcm},${l2_dcm}" >> ${RESULTS_DIR}/matrix_results.csv
done

# Run block multiplication tests with different block sizes
for size in 4096 6144 8192 10240; do
    for block_size in 128 256 512; do
        # Block multiplication - option 3
        echo "3" > input.txt
        echo "${size}" >> input.txt
        echo "${block_size}" >> input.txt
        echo "0" >> input.txt
        
        output=$(./matrix_product < input.txt)
        
        time=$(echo "$output" | grep "Time:" | grep -o '[0-9]\+\.[0-9]\+')
        l1_dcm=$(echo "$output" | grep "L1 DCM:" | grep -o '[0-9]\+')
        l2_dcm=$(echo "$output" | grep "L2 DCM:" | grep -o '[0-9]\+')
        
        echo "Block,${size},${block_size},${time},${l1_dcm},${l2_dcm}" >> ${RESULTS_DIR}/matrix_results.csv
    done
done

echo "Tests completed. Results saved to ${RESULTS_DIR}/matrix_results.csv"
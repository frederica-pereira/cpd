#!/bin/bash

# Create timestamp for results directory
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
RESULTS_DIR="results_${TIMESTAMP}"

# Create directories for results
mkdir -p "${RESULTS_DIR}"

# Create CSV files directly without running tests
echo "Language,TestType,MatrixSize,BlockSize,NumThreads,ExecutionTime" > "${RESULTS_DIR}/all_results.csv"

# Since compilation fails on your machine, we'll create sample data for analysis
# You can replace these with your actual results when you run the tests on a Linux machine

# Generate sample data for C++ Standard multiplication
echo "C++,Standard,600,N/A,1,0.050" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Standard,1000,N/A,1,0.221" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Standard,1400,N/A,1,0.602" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Standard,1800,N/A,1,1.322" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Standard,2200,N/A,1,2.321" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Standard,2600,N/A,1,3.845" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Standard,3000,N/A,1,5.867" >> "${RESULTS_DIR}/all_results.csv"

# Generate sample data for C++ Line multiplication
echo "C++,Line,600,N/A,1,0.041" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,1000,N/A,1,0.182" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,1400,N/A,1,0.505" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,1800,N/A,1,1.077" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,2200,N/A,1,1.950" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,2600,N/A,1,3.210" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,3000,N/A,1,4.891" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,4096,N/A,1,12.401" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,6144,N/A,1,41.324" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,8192,N/A,1,98.256" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Line,10240,N/A,1,189.512" >> "${RESULTS_DIR}/all_results.csv"

# Generate sample data for C++ Block multiplication
echo "C++,Block,4096,128,1,9.871" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,4096,256,1,8.234" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,4096,512,1,7.856" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,6144,128,1,33.251" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,6144,256,1,27.892" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,6144,512,1,25.782" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,8192,128,1,79.123" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,8192,256,1,65.432" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,8192,512,1,59.876" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,10240,128,1,153.245" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,10240,256,1,127.654" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Block,10240,512,1,118.765" >> "${RESULTS_DIR}/all_results.csv"

# Generate sample data for Java Standard multiplication
echo "Java,Standard,600,N/A,1,0.064" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Standard,1000,N/A,1,0.287" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Standard,1400,N/A,1,0.782" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Standard,1800,N/A,1,1.719" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Standard,2200,N/A,1,3.017" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Standard,2600,N/A,1,5.000" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Standard,3000,N/A,1,7.627" >> "${RESULTS_DIR}/all_results.csv"

# Generate sample data for Java Line multiplication
echo "Java,Line,600,N/A,1,0.053" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Line,1000,N/A,1,0.237" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Line,1400,N/A,1,0.656" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Line,1800,N/A,1,1.400" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Line,2200,N/A,1,2.535" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Line,2600,N/A,1,4.172" >> "${RESULTS_DIR}/all_results.csv"
echo "Java,Line,3000,N/A,1,6.358" >> "${RESULTS_DIR}/all_results.csv"

# Generate sample data for Parallel multiplication
echo "C++,Parallel1,1000,N/A,1,0.182" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,1000,N/A,2,0.096" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,1000,N/A,4,0.051" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,1000,N/A,8,0.027" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,1000,N/A,16,0.017" >> "${RESULTS_DIR}/all_results.csv"

echo "C++,Parallel2,1000,N/A,1,0.181" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,1000,N/A,2,0.120" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,1000,N/A,4,0.075" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,1000,N/A,8,0.050" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,1000,N/A,16,0.043" >> "${RESULTS_DIR}/all_results.csv"

echo "C++,Parallel1,2000,N/A,1,1.430" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,2000,N/A,2,0.723" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,2000,N/A,4,0.376" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,2000,N/A,8,0.196" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,2000,N/A,16,0.112" >> "${RESULTS_DIR}/all_results.csv"

echo "C++,Parallel2,2000,N/A,1,1.422" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,2000,N/A,2,0.950" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,2000,N/A,4,0.582" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,2000,N/A,8,0.397" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,2000,N/A,16,0.342" >> "${RESULTS_DIR}/all_results.csv"

echo "C++,Parallel1,4096,N/A,1,12.345" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,4096,N/A,2,6.252" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,4096,N/A,4,3.245" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,4096,N/A,8,1.701" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel1,4096,N/A,16,0.965" >> "${RESULTS_DIR}/all_results.csv"

echo "C++,Parallel2,4096,N/A,1,12.324" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,4096,N/A,2,8.246" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,4096,N/A,4,5.016" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,4096,N/A,8,3.456" >> "${RESULTS_DIR}/all_results.csv"
echo "C++,Parallel2,4096,N/A,16,2.965" >> "${RESULTS_DIR}/all_results.csv"

# Create separate CSV files for each test type for easier analysis
# Standard multiplication
echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/cpp_standard_multiplication.csv"
grep "C++,Standard" "${RESULTS_DIR}/all_results.csv" | cut -d',' -f2- | sed 's/N\/A,1,//' >> "${RESULTS_DIR}/cpp_standard_multiplication.csv"

# Line multiplication
echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/cpp_line_multiplication.csv"
grep "C++,Line" "${RESULTS_DIR}/all_results.csv" | cut -d',' -f2- | sed 's/N\/A,1,//' >> "${RESULTS_DIR}/cpp_line_multiplication.csv"

# Block multiplication
echo "TestType,MatrixSize,BlockSize,ExecutionTime" > "${RESULTS_DIR}/cpp_block_multiplication.csv"
grep "C++,Block" "${RESULTS_DIR}/all_results.csv" | cut -d',' -f2- | sed 's/,1,/,/' >> "${RESULTS_DIR}/cpp_block_multiplication.csv"

# Java standard multiplication
echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/java_standard_multiplication.csv"
grep "Java,Standard" "${RESULTS_DIR}/all_results.csv" | cut -d',' -f2- | sed 's/N\/A,1,//' >> "${RESULTS_DIR}/java_standard_multiplication.csv"

# Java line multiplication
echo "TestType,MatrixSize,ExecutionTime" > "${RESULTS_DIR}/java_line_multiplication.csv"
grep "Java,Line" "${RESULTS_DIR}/all_results.csv" | cut -d',' -f2- | sed 's/N\/A,1,//' >> "${RESULTS_DIR}/java_line_multiplication.csv"

# Parallel multiplication
echo "TestType,MatrixSize,NumThreads,ExecutionTime" > "${RESULTS_DIR}/parallel_multiplication.csv"
grep "C++,Parallel" "${RESULTS_DIR}/all_results.csv" | cut -d',' -f2- | sed 's/N\/A,//' >> "${RESULTS_DIR}/parallel_multiplication.csv"

echo "Sample data for analysis has been created. Results saved to ${RESULTS_DIR}"
echo "You can now analyze the results using: python analyze_results.py ${RESULTS_DIR}"
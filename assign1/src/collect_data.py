import subprocess
import csv
import os
import re
import time

class TestResult:
    def __init__(self, test_type, matrix_size, block_size=-1, num_threads=1, execution_time=0, l1_dcm=0, l2_dcm=0):
        self.test_type = test_type
        self.matrix_size = matrix_size
        self.block_size = block_size
        self.num_threads = num_threads
        self.execution_time = execution_time
        self.l1_dcm = l1_dcm
        self.l2_dcm = l2_dcm

def compile_cpp_program():
    """Compile the C++ program"""
    print("Compiling C++ program...")
    try:
        subprocess.run(["g++", "MatrixProduct.cpp", "-o", "matrix_product", "-lpapi", "-O2"], check=True)
        print("C++ program compiled successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error compiling C++ program: {e}")
        exit(1)

def compile_parallel_cpp_program():
    """Compile the parallel C++ program"""
    print("Compiling parallel C++ program...")
    try:
        subprocess.run(["g++", "parallel.cpp", "-o", "parallel_matrix_product", "-fopenmp", "-O2"], check=True)
        print("Parallel C++ program compiled successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error compiling parallel C++ program: {e}")
        exit(1)

def compile_java_program():
    """Compile the Java program"""
    print("Compiling Java program...")
    try:
        subprocess.run(["javac", "MatrixProduct.java"], check=True)
        print("Java program compiled successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error compiling Java program: {e}")
        exit(1)

def run_cpp_test(matrix_size, test_type, block_size=-1):
    """Run a test with the C++ program and return results"""
    print(f"Running C++ {test_type} test with matrix size {matrix_size}" + 
          (f" and block size {block_size}" if block_size != -1 else ""))
    
    # Prepare input string based on test type
    if test_type == "Standard":
        input_str = f"1\n{matrix_size}\n0\n"
    elif test_type == "Line":
        input_str = f"2\n{matrix_size}\n0\n"
    elif test_type == "Block":
        input_str = f"3\n{matrix_size}\n{block_size}\n0\n"
    else:
        raise ValueError(f"Unknown test type: {test_type}")
    
    # Run the program
    try:
        result = subprocess.run(
            ["./matrix_product"], 
            input=input_str.encode(), 
            capture_output=True, 
            text=True, 
            check=True
        )
        
        # Extract execution time
        time_match = re.search(r"Time: (\d+\.\d+) seconds", result.stdout)
        execution_time = float(time_match.group(1)) if time_match else 0
        
        # Extract L1 and L2 cache misses
        l1_match = re.search(r"L1 DCM: (\d+)", result.stdout)
        l2_match = re.search(r"L2 DCM: (\d+)", result.stdout)
        
        l1_dcm = int(l1_match.group(1)) if l1_match else 0
        l2_dcm = int(l2_match.group(1)) if l2_match else 0
        
        return TestResult(test_type, matrix_size, block_size, 1, execution_time, l1_dcm, l2_dcm)
    
    except subprocess.CalledProcessError as e:
        print(f"Error running C++ test: {e}")
        print(f"Standard output: {e.stdout}")
        print(f"Standard error: {e.stderr}")
        return None

def run_parallel_cpp_test(matrix_size, version, num_threads):
    """Run a test with the parallel C++ program and return results"""
    print(f"Running Parallel{version} test with matrix size {matrix_size} and {num_threads} threads")
    
    # Set environment variable for number of threads
    my_env = os.environ.copy()
    my_env["OMP_NUM_THREADS"] = str(num_threads)
    
    # Prepare input string
    input_str = f"{matrix_size}\n"
    
    # Run the program
    try:
        result = subprocess.run(
            ["./parallel_matrix_product"], 
            input=input_str.encode(), 
            capture_output=True, 
            text=True, 
            check=True,
            env=my_env
        )
        
        # Extract execution time based on version
        if version == 1:
            time_match = re.search(r"Parallel 1 Time: (\d+\.\d+) seconds", result.stdout)
        else:
            time_match = re.search(r"Parallel 2 Time: (\d+\.\d+) seconds", result.stdout)
            
        execution_time = float(time_match.group(1)) if time_match else 0
        
        # Create a test result (no PAPI for parallel version)
        return TestResult(f"Parallel{version}", matrix_size, -1, num_threads, execution_time, 0, 0)
    
    except subprocess.CalledProcessError as e:
        print(f"Error running parallel test: {e}")
        print(f"Standard output: {e.stdout}")
        print(f"Standard error: {e.stderr}")
        return None

def run_java_test(matrix_size, test_type, block_size=-1):
    """Run a test with the Java program and return results"""
    print(f"Running Java {test_type} test with matrix size {matrix_size}" + 
          (f" and block size {block_size}" if block_size != -1 else ""))
    
    # Prepare input string based on test type
    if test_type == "Standard":
        input_str = f"1\n{matrix_size}\n0\n"
    elif test_type == "Line":
        input_str = f"2\n{matrix_size}\n0\n"
    elif test_type == "Block":
        input_str = f"3\n{matrix_size}\n{block_size}\n0\n"
    else:
        raise ValueError(f"Unknown test type: {test_type}")
    
    # Run the program
    try:
        result = subprocess.run(
            ["java", "MatrixMultiplication"], 
            input=input_str.encode(), 
            capture_output=True, 
            text=True, 
            check=True
        )
        
        # Extract execution time
        time_match = re.search(r"Time: (\d+\.\d+) seconds", result.stdout)
        execution_time = float(time_match.group(1)) if time_match else 0
        
        # Java doesn't have PAPI, so L1 and L2 cache misses are 0
        return TestResult(test_type, matrix_size, block_size, execution_time, 0, 0)
    
    except subprocess.CalledProcessError as e:
        print(f"Error running Java test: {e}")
        print(f"Standard output: {e.stdout}")
        print(f"Standard error: {e.stderr}")
        return None

def save_results_to_csv(results, language):
    """Save test results to CSV files"""
    # Create directory for results if it doesn't exist
    os.makedirs("results", exist_ok=True)
    
    # Create separate CSV files for each test type
    standard_file = open(f"results/{language}_standard_multiplication.csv", "w", newline="")
    line_file = open(f"results/{language}_line_multiplication.csv", "w", newline="")
    block_file = open(f"results/{language}_block_multiplication.csv", "w", newline="")
    
    # For parallel version if C++
    if language == "cpp":
        parallel_file = open(f"results/parallel_multiplication.csv", "w", newline="")
        parallel_writer = csv.writer(parallel_file)
        parallel_writer.writerow(["TestType", "MatrixSize", "NumThreads", "ExecutionTime"])
    
    # Create CSV writers
    standard_writer = csv.writer(standard_file)
    line_writer = csv.writer(line_file)
    block_writer = csv.writer(block_file)
    
    # Write headers
    standard_writer.writerow(["TestType", "MatrixSize", "ExecutionTime", "L1_DCM", "L2_DCM"])
    line_writer.writerow(["TestType", "MatrixSize", "ExecutionTime", "L1_DCM", "L2_DCM"])
    block_writer.writerow(["TestType", "MatrixSize", "BlockSize", "ExecutionTime", "L1_DCM", "L2_DCM"])
    
    # Write data
    for result in results:
        if result.test_type == "Standard":
            standard_writer.writerow([
                result.test_type,
                result.matrix_size,
                result.execution_time,
                result.l1_dcm,
                result.l2_dcm
            ])
        elif result.test_type == "Line":
            line_writer.writerow([
                result.test_type,
                result.matrix_size,
                result.execution_time,
                result.l1_dcm,
                result.l2_dcm
            ])
        elif result.test_type == "Block":
            block_writer.writerow([
                result.test_type,
                result.matrix_size,
                result.block_size,
                result.execution_time,
                result.l1_dcm,
                result.l2_dcm
            ])
        elif result.test_type.startswith("Parallel") and language == "cpp":
            parallel_writer.writerow([
                result.test_type,
                result.matrix_size,
                result.num_threads,
                result.execution_time
            ])
    
    # Close files
    standard_file.close()
    line_file.close()
    block_file.close()
    
    if language == "cpp":
        parallel_file.close()
    
    print(f"Results saved to CSV files in the 'results' directory for {language}")

def run_all_tests():
    """Run all tests and save results"""
    # Small matrix sizes from 600x600 to 3000x3000 with increments of 400
    small_sizes = [600, 1000, 1400, 1800, 2200, 2600, 3000]
    
    # Large matrix sizes from 4096x4096 to 10240x10240 with increments of 2048
    large_sizes = [4096, 6144, 8192, 10240]
    
    # Block sizes for block multiplication
    block_sizes = [128, 256, 512]
    
    # Thread counts for parallel tests
    thread_counts = [1, 2, 4, 8, 16]
    
    # Lists to store results
    cpp_results = []
    java_results = []
    
    # Compile programs
    compile_cpp_program()
    compile_java_program()
    compile_parallel_cpp_program()
    
    # Run tests for small matrix sizes
    print("\nRunning tests for small matrix sizes...")
    for size in small_sizes:
        # C++ tests
        cpp_results.append(run_cpp_test(size, "Standard"))
        cpp_results.append(run_cpp_test(size, "Line"))
        
        # Java tests
        java_results.append(run_java_test(size, "Standard"))
        java_results.append(run_java_test(size, "Line"))
    
    # Run tests for large matrix sizes
    print("\nRunning tests for large matrix sizes...")
    for size in large_sizes:
        # C++ tests
        cpp_results.append(run_cpp_test(size, "Line"))
        
        # Block multiplication with different block sizes
        for block_size in block_sizes:
            cpp_results.append(run_cpp_test(size, "Block", block_size))
    
    # Run parallel tests
    print("\nRunning parallel tests...")
    # Use a subset of sizes for parallel tests to keep runtime reasonable
    parallel_sizes = [1000, 2000, 4096]
    
    for size in parallel_sizes:
        for num_threads in thread_counts:
            # Run both parallel versions
            cpp_results.append(run_parallel_cpp_test(size, 1, num_threads))
            cpp_results.append(run_parallel_cpp_test(size, 2, num_threads))
    
    # Save results to CSV
    save_results_to_csv(cpp_results, "cpp")
    save_results_to_csv(java_results, "java")
    
    # Create a combined CSV file with all results
    create_combined_csv(cpp_results, java_results)

def create_combined_csv(cpp_results, java_results):
    """Create a combined CSV file with all results"""
    with open("results/all_results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Language", "TestType", "MatrixSize", "BlockSize", "NumThreads", "ExecutionTime", "L1_DCM", "L2_DCM"])
        
        # Write C++ results
        for result in cpp_results:
            writer.writerow([
                "C++",
                result.test_type,
                result.matrix_size,
                result.block_size if result.block_size != -1 else "N/A",
                result.num_threads,
                result.execution_time,
                result.l1_dcm,
                result.l2_dcm
            ])
        
        # Write Java results
        for result in java_results:
            writer.writerow([
                "Java",
                result.test_type,
                result.matrix_size,
                result.block_size if result.block_size != -1 else "N/A",
                result.num_threads,
                result.execution_time,
                0,  # Java doesn't have PAPI
                0   # Java doesn't have PAPI
            ])
    
    print("Combined results saved to results/all_results.csv")

if __name__ == "__main__":
    # Create timestamp for results directory
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    os.makedirs(f"results_{timestamp}", exist_ok=True)
    os.chdir(f"results_{timestamp}")
    
    print("Starting matrix multiplication performance tests...")
    run_all_tests()
    print("All tests completed!")
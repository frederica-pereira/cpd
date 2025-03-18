import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
import sys
from matplotlib.ticker import ScalarFormatter

def load_data(results_dir):
    """Load data from CSV files"""
    data = {}
    
    # Load standard multiplication data
    if os.path.exists(f"{results_dir}/cpp_standard_multiplication.csv"):
        data['cpp_standard'] = pd.read_csv(f"{results_dir}/cpp_standard_multiplication.csv")
    
    if os.path.exists(f"{results_dir}/java_standard_multiplication.csv"):
        data['java_standard'] = pd.read_csv(f"{results_dir}/java_standard_multiplication.csv")
    
    # Load line multiplication data
    if os.path.exists(f"{results_dir}/cpp_line_multiplication.csv"):
        data['cpp_line'] = pd.read_csv(f"{results_dir}/cpp_line_multiplication.csv")
    
    if os.path.exists(f"{results_dir}/java_line_multiplication.csv"):
        data['java_line'] = pd.read_csv(f"{results_dir}/java_line_multiplication.csv")
    
    # Load block multiplication data
    if os.path.exists(f"{results_dir}/cpp_block_multiplication.csv"):
        data['cpp_block'] = pd.read_csv(f"{results_dir}/cpp_block_multiplication.csv")
    
    # Load parallel data
    if os.path.exists(f"{results_dir}/parallel_multiplication.csv"):
        data['parallel'] = pd.read_csv(f"{results_dir}/parallel_multiplication.csv")
    
    # Load combined data
    if os.path.exists(f"{results_dir}/all_results.csv"):
        data['all'] = pd.read_csv(f"{results_dir}/all_results.csv")
    
    return data

def create_execution_time_plot(data):
    """Create plot comparing execution times between languages and algorithms"""
    plt.figure(figsize=(12, 8))
    
    # Extract data for small matrix sizes
    cpp_standard = data.get('cpp_standard')
    java_standard = data.get('java_standard')
    cpp_line = data.get('cpp_line')
    java_line = data.get('java_line')
    
    if cpp_standard is not None and java_standard is not None:
        plt.plot(cpp_standard['MatrixSize'], cpp_standard['ExecutionTime'], 'o-', label='C++ Standard')
        plt.plot(java_standard['MatrixSize'], java_standard['ExecutionTime'], 's-', label='Java Standard')
    
    if cpp_line is not None and java_line is not None:
        plt.plot(cpp_line['MatrixSize'], cpp_line['ExecutionTime'], '^-', label='C++ Line')
        plt.plot(java_line['MatrixSize'], java_line['ExecutionTime'], 'v-', label='Java Line')
    
    plt.title('Execution Time Comparison (Small Matrices)')
    plt.xlabel('Matrix Size')
    plt.ylabel('Execution Time (seconds)')
    plt.grid(True)
    plt.legend()
    plt.savefig('small_matrix_execution_time.png')
    plt.close()
    
    # Also create log-log plot for better visualization
    if any(x is not None for x in [cpp_standard, java_standard, cpp_line, java_line]):
        plt.figure(figsize=(12, 8))
        
        if cpp_standard is not None:
            plt.loglog(cpp_standard['MatrixSize'], cpp_standard['ExecutionTime'], 'o-', label='C++ Standard')
        if java_standard is not None:
            plt.loglog(java_standard['MatrixSize'], java_standard['ExecutionTime'], 's-', label='Java Standard')
        if cpp_line is not None:
            plt.loglog(cpp_line['MatrixSize'], cpp_line['ExecutionTime'], '^-', label='C++ Line')
        if java_line is not None:
            plt.loglog(java_line['MatrixSize'], java_line['ExecutionTime'], 'v-', label='Java Line')
        
        plt.title('Execution Time Comparison (Log-Log Scale)')
        plt.xlabel('Matrix Size (log scale)')
        plt.ylabel('Execution Time (seconds, log scale)')
        plt.grid(True)
        plt.legend()
        plt.savefig('log_log_execution_time.png')
        plt.close()

def create_block_size_plot(data):
    """Create plot comparing different block sizes for block multiplication"""
    cpp_block = data.get('cpp_block')
    
    if cpp_block is not None:
        # Group by matrix size and block size
        grouped = cpp_block.groupby(['MatrixSize', 'BlockSize'])['ExecutionTime'].mean().reset_index()
        
        plt.figure(figsize=(12, 8))
        
        # Plot for each block size
        for block_size in grouped['BlockSize'].unique():
            subset = grouped[grouped['BlockSize'] == block_size]
            plt.plot(subset['MatrixSize'], subset['ExecutionTime'], 'o-', label=f'Block Size {block_size}')
        
        plt.title('Execution Time for Different Block Sizes')
        plt.xlabel('Matrix Size')
        plt.ylabel('Execution Time (seconds)')
        plt.grid(True)
        plt.legend()
        plt.savefig('block_size_execution_time.png')
        plt.close()
        
        # Create bar chart for each matrix size
        for matrix_size in grouped['MatrixSize'].unique():
            plt.figure(figsize=(10, 6))
            
            # Get data for this matrix size
            matrix_data = grouped[grouped['MatrixSize'] == matrix_size]
            
            # Create bar chart
            plt.bar(matrix_data['BlockSize'].astype(str), matrix_data['ExecutionTime'])
            
            plt.title(f'Block Size Comparison for Matrix Size {matrix_size}')
            plt.xlabel('Block Size')
            plt.ylabel('Execution Time (seconds)')
            plt.grid(True, axis='y')
            plt.savefig(f'block_size_comparison_{matrix_size}.png')
            plt.close()

def create_cache_misses_plot(data):
    """Create plots for L1 and L2 cache misses"""
    all_data = data.get('all')
    
    if all_data is not None:
        # Filter only C++ data and sequential algorithms
        cpp_data = all_data[(all_data['Language'] == 'C++') & 
                            (all_data['TestType'].isin(['Standard', 'Line', 'Block']))]
        
        # Create L1 cache misses plot
        plt.figure(figsize=(12, 8))
        
        for test_type in cpp_data['TestType'].unique():
            subset = cpp_data[cpp_data['TestType'] == test_type]
            if test_type == 'Block':
                # For block algorithm, group by block size
                for block_size in subset['BlockSize'].unique():
                    if block_size != 'N/A':
                        block_subset = subset[subset['BlockSize'] == block_size]
                        plt.plot(block_subset['MatrixSize'], block_subset['L1_DCM'], 'o-', 
                                label=f'{test_type} (Block Size {block_size})')
            else:
                plt.plot(subset['MatrixSize'], subset['L1_DCM'], 'o-', label=test_type)
        
        plt.title('L1 Data Cache Misses')
        plt.xlabel('Matrix Size')
        plt.ylabel('L1 Cache Misses')
        plt.grid(True)
        plt.legend()
        plt.savefig('l1_cache_misses.png')
        plt.close()
        
        # Create L2 cache misses plot
        plt.figure(figsize=(12, 8))
        
        for test_type in cpp_data['TestType'].unique():
            subset = cpp_data[cpp_data['TestType'] == test_type]
            if test_type == 'Block':
                # For block algorithm, group by block size
                for block_size in subset['BlockSize'].unique():
                    if block_size != 'N/A':
                        block_subset = subset[subset['BlockSize'] == block_size]
                        plt.plot(block_subset['MatrixSize'], block_subset['L2_DCM'], 'o-', 
                                label=f'{test_type} (Block Size {block_size})')
            else:
                plt.plot(subset['MatrixSize'], subset['L2_DCM'], 'o-', label=test_type)
        
        plt.title('L2 Data Cache Misses')
        plt.xlabel('Matrix Size')
        plt.ylabel('L2 Cache Misses')
        plt.grid(True)
        plt.legend()
        plt.savefig('l2_cache_misses.png')
        plt.close()
        
        # Create normalized cache misses per matrix element plot
        plt.figure(figsize=(12, 8))
        
        for test_type in cpp_data['TestType'].unique():
            subset = cpp_data[cpp_data['TestType'] == test_type]
            
            # Calculate elements for each matrix size (n^2)
            subset['Elements'] = subset['MatrixSize'] * subset['MatrixSize']
            
            # Calculate misses per element
            subset['L1_Misses_Per_Element'] = subset['L1_DCM'] / subset['Elements']
            
            if test_type == 'Block':
                # For block algorithm, group by block size
                for block_size in subset['BlockSize'].unique():
                    if block_size != 'N/A':
                        block_subset = subset[subset['BlockSize'] == block_size]
                        plt.plot(block_subset['MatrixSize'], block_subset['L1_Misses_Per_Element'], 'o-', 
                                label=f'{test_type} (Block Size {block_size})')
            else:
                plt.plot(subset['MatrixSize'], subset['L1_Misses_Per_Element'], 'o-', label=test_type)
        
        plt.title('L1 Cache Misses per Matrix Element')
        plt.xlabel('Matrix Size')
        plt.ylabel('L1 Cache Misses / Element')
        plt.grid(True)
        plt.legend()
        plt.savefig('l1_cache_misses_per_element.png')
        plt.close()

def create_parallel_speedup_plot(data):
    """Create plot showing speedup with different thread counts"""
    parallel_data = data.get('parallel')
    
    if parallel_data is not None:
        # Calculate speedup
        # Group by matrix size and test type
        grouped = parallel_data.groupby(['MatrixSize', 'TestType'])
        
        speedup_data = []
        
        for (matrix_size, test_type), group in grouped:
            # Get the execution time for 1 thread (sequential)
            seq_time = group[group['NumThreads'] == 1]['ExecutionTime'].values
            if len(seq_time) > 0:
                seq_time = seq_time[0]
                
                # Calculate speedup for each thread count
                for _, row in group.iterrows():
                    speedup = seq_time / row['ExecutionTime']
                    speedup_data.append({
                        'MatrixSize': matrix_size,
                        'TestType': test_type,
                        'NumThreads': row['NumThreads'],
                        'Speedup': speedup,
                        'Efficiency': speedup / row['NumThreads'] if row['NumThreads'] > 0 else 0
                    })
        
        speedup_df = pd.DataFrame(speedup_data)
        
        # Create speedup plot
        plt.figure(figsize=(12, 8))
        
        # Plot for each matrix size and algorithm
        for test_type in speedup_df['TestType'].unique():
            for matrix_size in speedup_df['MatrixSize'].unique():
                subset = speedup_df[(speedup_df['TestType'] == test_type) & 
                                    (speedup_df['MatrixSize'] == matrix_size)]
                if len(subset) > 0:
                    plt.plot(subset['NumThreads'], subset['Speedup'], 'o-',
                            label=f'{test_type} (Size {matrix_size})')
        
        # Plot ideal speedup (diagonal line)
        max_threads = speedup_df['NumThreads'].max()
        plt.plot([1, max_threads], [1, max_threads], 'k--', label='Ideal Speedup')
        
        plt.title('Speedup vs Number of Threads')
        plt.xlabel('Number of Threads')
        plt.ylabel('Speedup')
        plt.grid(True)
        plt.legend()
        plt.savefig('parallel_speedup.png')
        plt.close()
        
        # Create efficiency plot
        plt.figure(figsize=(12, 8))
        
        # Plot for each matrix size and algorithm
        for test_type in speedup_df['TestType'].unique():
            for matrix_size in speedup_df['MatrixSize'].unique():
                subset = speedup_df[(speedup_df['TestType'] == test_type) & 
                                    (speedup_df['MatrixSize'] == matrix_size)]
                if len(subset) > 0:
                    plt.plot(subset['NumThreads'], subset['Efficiency'], 'o-',
                            label=f'{test_type} (Size {matrix_size})')
        
        # Plot ideal efficiency (horizontal line at 1.0)
        plt.axhline(y=1.0, color='k', linestyle='--', label='Ideal Efficiency')
        
        plt.title('Efficiency vs Number of Threads')
        plt.xlabel('Number of Threads')
        plt.ylabel('Efficiency (Speedup/Threads)')
        plt.grid(True)
        plt.legend()
        plt.savefig('parallel_efficiency.png')
        plt.close()
        
        # Create comparison between parallel versions
        plt.figure(figsize=(12, 8))
        
        # Group by matrix size, test type and number of threads
        performance_comparison = grouped.mean().reset_index()
        
        # For each matrix size, create a group of bars for each parallel version
        for matrix_size in performance_comparison['MatrixSize'].unique():
            plt.figure(figsize=(10, 6))
            
            # Get data for this matrix size
            matrix_data = performance_comparison[performance_comparison['MatrixSize'] == matrix_size]
            
            # Prepare data for grouped bar chart
            test_types = matrix_data['TestType'].unique()
            thread_counts = sorted(matrix_data['NumThreads'].unique())
            
            x = np.arange(len(thread_counts))  # the label locations
            width = 0.35  # the width of the bars
            
            fig, ax = plt.subplots(figsize=(12, 8))
            
            # Plot bars for each parallel version
            for i, test_type in enumerate(test_types):
                test_data = matrix_data[matrix_data['TestType'] == test_type]
                test_data = test_data.sort_values('NumThreads')
                
                ax.bar(x + (i - 0.5 * (len(test_types) - 1)) * width / len(test_types), 
                       test_data['ExecutionTime'], 
                       width / len(test_types), 
                       label=test_type)
            
            # Add labels and title
            ax.set_xlabel('Number of Threads')
            ax.set_ylabel('Execution Time (seconds)')
            ax.set_title(f'Parallel Implementations Comparison (Matrix Size {matrix_size})')
            ax.set_xticks(x)
            ax.set_xticklabels(thread_counts)
            ax.legend()
            
            plt.grid(True, axis='y')
            plt.tight_layout()
            plt.savefig(f'parallel_comparison_{matrix_size}.png')
            plt.close()

def create_mflops_plot(data):
    """Create plot showing MFlops for different algorithms"""
    cpp_data = data.get('all')
    
    if cpp_data is not None:
        # Filter C++ data only
        cpp_data = cpp_data[cpp_data['Language'] == 'C++']
        
        # Calculate MFlops
        # For matrix multiplication: 2*n^3 floating point operations
        cpp_data['MatrixElements'] = cpp_data['MatrixSize'] * cpp_data['MatrixSize']
        cpp_data['Flops'] = 2 * cpp_data['MatrixSize'] ** 3  # 2*n^3 operations
        cpp_data['MFlops'] = cpp_data['Flops'] / (cpp_data['ExecutionTime'] * 1_000_000)  # Convert to MFlops
        
        # Create MFlops plot for sequential algorithms
        plt.figure(figsize=(12, 8))
        
        for test_type in ['Standard', 'Line', 'Block']:
            subset = cpp_data[cpp_data['TestType'] == test_type]
            
            if test_type == 'Block':
                # For block algorithm, group by block size
                for block_size in subset['BlockSize'].unique():
                    if block_size != 'N/A':
                        block_subset = subset[subset['BlockSize'] == block_size]
                        plt.plot(block_subset['MatrixSize'], block_subset['MFlops'], 'o-', 
                                label=f'{test_type} (Block Size {block_size})')
            else:
                plt.plot(subset['MatrixSize'], subset['MFlops'], 'o-', label=test_type)
        
        plt.title('Performance in MFlops')
        plt.xlabel('Matrix Size')
        plt.ylabel('MFlops')
        plt.grid(True)
        plt.legend()
        plt.savefig('mflops_comparison.png')
        plt.close()
        
        # Create MFlops plot for parallel algorithms
        plt.figure(figsize=(12, 8))
        
        parallel_data = cpp_data[cpp_data['TestType'].str.startswith('Parallel')]
        
        if len(parallel_data) > 0:
            for test_type in parallel_data['TestType'].unique():
                for num_threads in parallel_data['NumThreads'].unique():
                    subset = parallel_data[(parallel_data['TestType'] == test_type) & 
                                          (parallel_data['NumThreads'] == num_threads)]
                    plt.plot(subset['MatrixSize'], subset['MFlops'], 'o-', 
                            label=f'{test_type} ({num_threads} Threads)')
            
            plt.title('Parallel Performance in MFlops')
            plt.xlabel('Matrix Size')
            plt.ylabel('MFlops')
            plt.grid(True)
            plt.legend()
            plt.savefig('parallel_mflops.png')
            plt.close()

def main():
    if len(sys.argv) < 2:
        print("Usage: python analyze_results.py <results_directory>")
        sys.exit(1)
    
    results_dir = sys.argv[1]
    
    if not os.path.exists(results_dir):
        print(f"Error: Results directory '{results_dir}' does not exist.")
        sys.exit(1)
    
    print(f"Loading data from '{results_dir}'...")
    data = load_data(results_dir)
    
    # Create output directory for plots
    plots_dir = os.path.join(results_dir, "plots")
    os.makedirs(plots_dir, exist_ok=True)
    os.chdir(plots_dir)
    
    print("Creating execution time plots...")
    create_execution_time_plot(data)
    
    print("Creating block size plots...")
    create_block_size_plot(data)
    
    print("Creating cache misses plots...")
    create_cache_misses_plot(data)
    
    print("Creating parallel speedup plots...")
    create_parallel_speedup_plot(data)
    
    print("Creating MFlops plots...")
    create_mflops_plot(data)
    
    print(f"All plots saved to '{plots_dir}'")

if __name__ == "__main__":
    main()
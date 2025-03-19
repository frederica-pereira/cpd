import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
import sys

def load_data(results_dir):
    """Load and clean data from CSV files"""
    data = {}
    
    # Load standard multiplication data for C++
    if os.path.exists(f"{results_dir}/standard_multiplication.csv"):
        data['cpp_standard'] = pd.read_csv(f"{results_dir}/standard_multiplication.csv")
        # Clean data if needed
        if 'ExecutionTime' in data['cpp_standard'].columns:
            data['cpp_standard'] = data['cpp_standard'][data['cpp_standard']['ExecutionTime'].notna()]
    
    # Load Java standard data
    if os.path.exists(f"{results_dir}/java_standard_multiplication.csv"):
        data['java_standard'] = pd.read_csv(f"{results_dir}/java_standard_multiplication.csv")
        # If execution times are missing, we might need to exclude this
    
    # Load line multiplication data for C++
    if os.path.exists(f"{results_dir}/line_multiplication.csv"):
        data['cpp_line'] = pd.read_csv(f"{results_dir}/line_multiplication.csv")
        if 'ExecutionTime' in data['cpp_line'].columns:
            data['cpp_line'] = data['cpp_line'][data['cpp_line']['ExecutionTime'].notna()]
    
    # Load Java line data
    if os.path.exists(f"{results_dir}/java_line_multiplication.csv"):
        data['java_line'] = pd.read_csv(f"{results_dir}/java_line_multiplication.csv")
        # If execution times are missing, we might need to exclude this
    
    # Load block multiplication data
    if os.path.exists(f"{results_dir}/block_multiplication.csv"):
        data['cpp_block'] = pd.read_csv(f"{results_dir}/block_multiplication.csv")
        if 'ExecutionTime' in data['cpp_block'].columns:
            data['cpp_block'] = data['cpp_block'][data['cpp_block']['ExecutionTime'].notna()]
    
    # Load combined data if needed
    if os.path.exists(f"{results_dir}/all_results.csv"):
        all_data = pd.read_csv(f"{results_dir}/all_results.csv")
        # Filter out rows with missing execution times
        data['all'] = all_data[all_data['ExecutionTime'].notna()]
    
    return data

def create_execution_time_plot_cpp_java(data, output_dir):
    """Create plot comparing execution times between C++ and Java for Standard and Line multiplication"""
    plt.figure(figsize=(12, 8))
    
    # Extract data
    cpp_standard = data.get('cpp_standard')
    java_standard = data.get('java_standard')
    cpp_line = data.get('cpp_line')
    java_line = data.get('java_line')
    
    # Plot C++ data
    if cpp_standard is not None and 'ExecutionTime' in cpp_standard.columns:
        plt.plot(cpp_standard['MatrixSize'], cpp_standard['ExecutionTime'], 'bo-', linewidth=2, markersize=8, label='C++ Standard')
    
    if cpp_line is not None and 'ExecutionTime' in cpp_line.columns:
        plt.plot(cpp_line['MatrixSize'], cpp_line['ExecutionTime'], 'go-', linewidth=2, markersize=8, label='C++ Line')
    
    # Plot Java data if available
    if java_standard is not None and 'ExecutionTime' in java_standard.columns:
        java_standard_valid = java_standard[java_standard['ExecutionTime'].notna()]
        if not java_standard_valid.empty:
            plt.plot(java_standard_valid['MatrixSize'], java_standard_valid['ExecutionTime'], 'rs-', linewidth=2, markersize=8, label='Java Standard')
    
    if java_line is not None and 'ExecutionTime' in java_line.columns:
        java_line_valid = java_line[java_line['ExecutionTime'].notna()]
        if not java_line_valid.empty:
            plt.plot(java_line_valid['MatrixSize'], java_line_valid['ExecutionTime'], 'ms-', linewidth=2, markersize=8, label='Java Line')
    
    plt.title('Execution Time Comparison: C++ vs Java', fontsize=16)
    plt.xlabel('Matrix Size', fontsize=14)
    plt.ylabel('Execution Time (seconds)', fontsize=14)
    plt.grid(True)
    plt.legend(fontsize=12)
    plt.tight_layout()
    
    # Save the plot
    output_path = os.path.join(output_dir, 'execution_time_cpp_java.png')
    plt.savefig(output_path, dpi=300)
    print(f"Saved execution time plot to {output_path}")
    plt.close()
    
    # Create logarithmic scale plot for better visualization of small differences
    plt.figure(figsize=(12, 8))
    
    # Plot C++ data
    if cpp_standard is not None and 'ExecutionTime' in cpp_standard.columns:
        plt.semilogy(cpp_standard['MatrixSize'], cpp_standard['ExecutionTime'], 'bo-', linewidth=2, markersize=8, label='C++ Standard')
    
    if cpp_line is not None and 'ExecutionTime' in cpp_line.columns:
        plt.semilogy(cpp_line['MatrixSize'], cpp_line['ExecutionTime'], 'go-', linewidth=2, markersize=8, label='C++ Line')
    
    # Plot Java data if available
    if java_standard is not None and 'ExecutionTime' in java_standard.columns:
        java_standard_valid = java_standard[java_standard['ExecutionTime'].notna()]
        if not java_standard_valid.empty:
            plt.semilogy(java_standard_valid['MatrixSize'], java_standard_valid['ExecutionTime'], 'rs-', linewidth=2, markersize=8, label='Java Standard')
    
    if java_line is not None and 'ExecutionTime' in java_line.columns:
        java_line_valid = java_line[java_line['ExecutionTime'].notna()]
        if not java_line_valid.empty:
            plt.semilogy(java_line_valid['MatrixSize'], java_line_valid['ExecutionTime'], 'ms-', linewidth=2, markersize=8, label='Java Line')
    
    plt.title('Execution Time Comparison: C++ vs Java (Log Scale)', fontsize=16)
    plt.xlabel('Matrix Size', fontsize=14)
    plt.ylabel('Execution Time (seconds, log scale)', fontsize=14)
    plt.grid(True, which="both", ls="-")
    plt.legend(fontsize=12)
    plt.tight_layout()
    
    # Save the log plot
    output_path = os.path.join(output_dir, 'execution_time_cpp_java_log.png')
    plt.savefig(output_path, dpi=300)
    print(f"Saved logarithmic execution time plot to {output_path}")
    plt.close()

def create_cache_misses_plots(data, output_dir):
    """Create plots for L1 and L2 cache misses for C++ and Java implementations"""
    plt.figure(figsize=(12, 8))
    
    # Extract relevant data
    cpp_standard = data.get('cpp_standard')
    cpp_line = data.get('cpp_line')
    
    # Check if cache miss data is available
    have_cache_data = False
    
    # Clean and extract L1 cache miss data
    if cpp_standard is not None and 'L1_DCM' in cpp_standard.columns:
        # Clean and convert L1_DCM column if needed
        cpp_standard = cpp_standard[cpp_standard['L1_DCM'].notna()]
        if not cpp_standard.empty:
            plt.plot(cpp_standard['MatrixSize'], cpp_standard['L1_DCM'], 'bo-', linewidth=2, markersize=8, label='C++ Standard')
            have_cache_data = True
    
    if cpp_line is not None and 'L1_DCM' in cpp_line.columns:
        # Clean and convert L1_DCM column if needed
        cpp_line = cpp_line[cpp_line['L1_DCM'].notna()]
        if not cpp_line.empty:
            plt.plot(cpp_line['MatrixSize'], cpp_line['L1_DCM'], 'go-', linewidth=2, markersize=8, label='C++ Line')
            have_cache_data = True
    
    if have_cache_data:
        plt.title('L1 Data Cache Misses: Standard vs Line Multiplication', fontsize=16)
        plt.xlabel('Matrix Size', fontsize=14)
        plt.ylabel('L1 Cache Misses', fontsize=14)
        plt.grid(True)
        plt.legend(fontsize=12)
        plt.tight_layout()
        
        # Save the L1 cache miss plot
        output_path = os.path.join(output_dir, 'l1_cache_misses.png')
        plt.savefig(output_path, dpi=300)
        print(f"Saved L1 cache misses plot to {output_path}")
        plt.close()
        
        # Create logarithmic scale plot for L1 cache misses
        plt.figure(figsize=(12, 8))
        
        if cpp_standard is not None and not cpp_standard.empty:
            plt.semilogy(cpp_standard['MatrixSize'], cpp_standard['L1_DCM'], 'bo-', linewidth=2, markersize=8, label='C++ Standard')
        
        if cpp_line is not None and not cpp_line.empty:
            plt.semilogy(cpp_line['MatrixSize'], cpp_line['L1_DCM'], 'go-', linewidth=2, markersize=8, label='C++ Line')
        
        plt.title('L1 Data Cache Misses: Standard vs Line Multiplication (Log Scale)', fontsize=16)
        plt.xlabel('Matrix Size', fontsize=14)
        plt.ylabel('L1 Cache Misses (log scale)', fontsize=14)
        plt.grid(True, which="both", ls="-")
        plt.legend(fontsize=12)
        plt.tight_layout()
        
        # Save the log L1 cache miss plot
        output_path = os.path.join(output_dir, 'l1_cache_misses_log.png')
        plt.savefig(output_path, dpi=300)
        print(f"Saved logarithmic L1 cache misses plot to {output_path}")
        plt.close()
    else:
        print("Warning: No L1 cache miss data available")
    
    # L2 Cache misses plot
    plt.figure(figsize=(12, 8))
    have_l2_cache_data = False
    
    if cpp_standard is not None and 'L2_DCM' in cpp_standard.columns:
        # Clean and convert L2_DCM column if needed
        cpp_standard = cpp_standard[cpp_standard['L2_DCM'].notna()]
        if not cpp_standard.empty:
            plt.plot(cpp_standard['MatrixSize'], cpp_standard['L2_DCM'], 'bo-', linewidth=2, markersize=8, label='C++ Standard')
            have_l2_cache_data = True
    
    if cpp_line is not None and 'L2_DCM' in cpp_line.columns:
        # Clean and convert L2_DCM column if needed
        cpp_line = cpp_line[cpp_line['L2_DCM'].notna()]
        if not cpp_line.empty:
            plt.plot(cpp_line['MatrixSize'], cpp_line['L2_DCM'], 'go-', linewidth=2, markersize=8, label='C++ Line')
            have_l2_cache_data = True
    
    if have_l2_cache_data:
        plt.title('L2 Data Cache Misses: Standard vs Line Multiplication', fontsize=16)
        plt.xlabel('Matrix Size', fontsize=14)
        plt.ylabel('L2 Cache Misses', fontsize=14)
        plt.grid(True)
        plt.legend(fontsize=12)
        plt.tight_layout()
        
        # Save the L2 cache miss plot
        output_path = os.path.join(output_dir, 'l2_cache_misses.png')
        plt.savefig(output_path, dpi=300)
        print(f"Saved L2 cache misses plot to {output_path}")
        plt.close()
        
        # Create logarithmic scale plot for L2 cache misses
        plt.figure(figsize=(12, 8))
        
        if cpp_standard is not None and not cpp_standard.empty:
            plt.semilogy(cpp_standard['MatrixSize'], cpp_standard['L2_DCM'], 'bo-', linewidth=2, markersize=8, label='C++ Standard')
        
        if cpp_line is not None and not cpp_line.empty:
            plt.semilogy(cpp_line['MatrixSize'], cpp_line['L2_DCM'], 'go-', linewidth=2, markersize=8, label='C++ Line')
        
        plt.title('L2 Data Cache Misses: Standard vs Line Multiplication (Log Scale)', fontsize=16)
        plt.xlabel('Matrix Size', fontsize=14)
        plt.ylabel('L2 Cache Misses (log scale)', fontsize=14)
        plt.grid(True, which="both", ls="-")
        plt.legend(fontsize=12)
        plt.tight_layout()
        
        # Save the log L2 cache miss plot
        output_path = os.path.join(output_dir, 'l2_cache_misses_log.png')
        plt.savefig(output_path, dpi=300)
        print(f"Saved logarithmic L2 cache misses plot to {output_path}")
        plt.close()
    else:
        print("Warning: No L2 cache miss data available")

def create_mflops_plot(data, output_dir):
    """Create plot showing MFlops for different algorithms"""
    plt.figure(figsize=(12, 8))
    
    # Extract data
    cpp_standard = data.get('cpp_standard')
    java_standard = data.get('java_standard')
    cpp_line = data.get('cpp_line')
    java_line = data.get('java_line')
    
    # Calculate MFlops for C++ Standard
    if cpp_standard is not None and 'ExecutionTime' in cpp_standard.columns:
        cpp_standard = cpp_standard[cpp_standard['ExecutionTime'].notna()]
        if not cpp_standard.empty:
            # For matrix multiplication: 2*n^3 floating point operations
            cpp_standard['Flops'] = 2 * cpp_standard['MatrixSize'] ** 3  # 2*n^3 operations
            cpp_standard['MFlops'] = cpp_standard['Flops'] / (cpp_standard['ExecutionTime'] * 1_000_000)
            plt.plot(cpp_standard['MatrixSize'], cpp_standard['MFlops'], 'bo-', linewidth=2, markersize=8, label='C++ Standard')
    
    # Calculate MFlops for C++ Line
    if cpp_line is not None and 'ExecutionTime' in cpp_line.columns:
        cpp_line = cpp_line[cpp_line['ExecutionTime'].notna()]
        if not cpp_line.empty:
            cpp_line['Flops'] = 2 * cpp_line['MatrixSize'] ** 3
            cpp_line['MFlops'] = cpp_line['Flops'] / (cpp_line['ExecutionTime'] * 1_000_000)
            plt.plot(cpp_line['MatrixSize'], cpp_line['MFlops'], 'go-', linewidth=2, markersize=8, label='C++ Line')
    
    # Calculate MFlops for Java Standard if data is available
    if java_standard is not None and 'ExecutionTime' in java_standard.columns:
        java_standard_valid = java_standard[java_standard['ExecutionTime'].notna()]
        if not java_standard_valid.empty:
            java_standard_valid['Flops'] = 2 * java_standard_valid['MatrixSize'] ** 3
            java_standard_valid['MFlops'] = java_standard_valid['Flops'] / (java_standard_valid['ExecutionTime'] * 1_000_000)
            plt.plot(java_standard_valid['MatrixSize'], java_standard_valid['MFlops'], 'rs-', linewidth=2, markersize=8, label='Java Standard')
    
    # Calculate MFlops for Java Line if data is available
    if java_line is not None and 'ExecutionTime' in java_line.columns:
        java_line_valid = java_line[java_line['ExecutionTime'].notna()]
        if not java_line_valid.empty:
            java_line_valid['Flops'] = 2 * java_line_valid['MatrixSize'] ** 3
            java_line_valid['MFlops'] = java_line_valid['Flops'] / (java_line_valid['ExecutionTime'] * 1_000_000)
            plt.plot(java_line_valid['MatrixSize'], java_line_valid['MFlops'], 'ms-', linewidth=2, markersize=8, label='Java Line')
    
    plt.title('Performance in MFlops: C++ vs Java', fontsize=16)
    plt.xlabel('Matrix Size', fontsize=14)
    plt.ylabel('MFlops', fontsize=14)
    plt.grid(True)
    plt.legend(fontsize=12)
    plt.tight_layout()
    
    # Save the MFlops plot
    output_path = os.path.join(output_dir, 'mflops_comparison.png')
    plt.savefig(output_path, dpi=300)
    print(f"Saved MFlops comparison plot to {output_path}")
    plt.close()

def create_block_vs_line_plot(data, output_dir):
    """Create plot comparing execution times between Line and Block multiplication for C++"""
    plt.figure(figsize=(12, 8))
    
    # Extract data
    cpp_line = data.get('cpp_line')
    cpp_block = data.get('cpp_block')
    
    # Plot C++ Line data
    if cpp_line is not None and 'ExecutionTime' in cpp_line.columns:
        plt.plot(cpp_line['MatrixSize'], cpp_line['ExecutionTime'], 'go-', linewidth=2, markersize=8, label='C++ Line')
    
    # Plot C++ Block data - group by matrix size and get mean for each block size
    if cpp_block is not None and 'ExecutionTime' in cpp_block.columns:
        for block_size in cpp_block['BlockSize'].unique():
            block_data = cpp_block[cpp_block['BlockSize'] == block_size]
            plt.plot(block_data['MatrixSize'], block_data['ExecutionTime'], 'o-', linewidth=2, markersize=8, 
                     label=f'C++ Block (Size {block_size})')
    
    plt.title('Execution Time: Line vs Block Multiplication (C++)', fontsize=16)
    plt.xlabel('Matrix Size', fontsize=14)
    plt.ylabel('Execution Time (seconds)', fontsize=14)
    plt.grid(True)
    plt.legend(fontsize=12)
    plt.tight_layout()
    
    # Save the plot
    output_path = os.path.join(output_dir, 'cpp_line_vs_block.png')
    plt.savefig(output_path, dpi=300)
    print(f"Saved Line vs Block execution time plot to {output_path}")
    plt.close()
    
    # Create logarithmic scale plot
    plt.figure(figsize=(12, 8))
    
    if cpp_line is not None and 'ExecutionTime' in cpp_line.columns:
        plt.semilogy(cpp_line['MatrixSize'], cpp_line['ExecutionTime'], 'go-', linewidth=2, markersize=8, label='C++ Line')
    
    if cpp_block is not None and 'ExecutionTime' in cpp_block.columns:
        for block_size in cpp_block['BlockSize'].unique():
            block_data = cpp_block[cpp_block['BlockSize'] == block_size]
            plt.semilogy(block_data['MatrixSize'], block_data['ExecutionTime'], 'o-', linewidth=2, markersize=8, 
                     label=f'C++ Block (Size {block_size})')
    
    plt.title('Execution Time: Line vs Block Multiplication (C++, Log Scale)', fontsize=16)
    plt.xlabel('Matrix Size', fontsize=14)
    plt.ylabel('Execution Time (seconds, log scale)', fontsize=14)
    plt.grid(True, which="both", ls="-")
    plt.legend(fontsize=12)
    plt.tight_layout()
    
    # Save the log plot
    output_path = os.path.join(output_dir, 'cpp_line_vs_block_log.png')
    plt.savefig(output_path, dpi=300)
    print(f"Saved logarithmic Line vs Block execution time plot to {output_path}")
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
    
    print("Creating execution time plots for C++ and Java...")
    create_execution_time_plot_cpp_java(data, plots_dir)
    
    print("Creating cache misses plots...")
    create_cache_misses_plots(data, plots_dir)
    
    print("Creating MFlops plots...")
    create_mflops_plot(data, plots_dir)
    
    print("Creating Line vs Block multiplication plots for C++...")
    create_block_vs_line_plot(data, plots_dir)
    
    print(f"All plots saved to '{plots_dir}'")

if __name__ == "__main__":
    main()
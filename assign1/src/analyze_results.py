import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
import sys

def load_data(results_dir):
    """Load and clean data from CSV files with standardized format"""
    data = {}
    
    # Define filenames for input data
    filenames = {
        'cpp_standard': 'standard_multiplication.csv',
        'cpp_line': 'line_multiplication.csv',
        'cpp_block': 'block_multiplication.csv',
        'java_standard': 'java_standard_multiplication.csv',
        'java_line': 'java_line_multiplication.csv',
        'parallel': 'parallel_multiplication.csv'
    }
    
    # Load each file if it exists
    for key, filename in filenames.items():
        filepath = os.path.join(results_dir, filename)
        if os.path.exists(filepath):
            try:
                df = pd.read_csv(filepath)
                
                # Validate that required columns exist and standardize column names
                if key == 'cpp_block':
                    required_cols = ['MatrixSize', 'BlockSize', 'ExecutionTime']
                    # Ensure all required columns exist
                    if all(col in df.columns for col in required_cols):
                        # Keep only rows with valid execution times
                        data[key] = df[df['ExecutionTime'].notna()]
                    else:
                        print(f"Warning: '{filename}' is missing required columns: {required_cols}")
                        print(f"Available columns: {df.columns.tolist()}")
                
                elif key == 'parallel':
                    required_cols = ['Algorithm', 'MatrixSize', 'NumThreads', 'ExecutionTime']
                    # Ensure all required columns exist
                    if all(col in df.columns for col in required_cols):
                        # Keep only rows with valid execution times
                        data[key] = df[df['ExecutionTime'].notna()]
                    else:
                        print(f"Warning: '{filename}' is missing required columns: {required_cols}")
                        print(f"Available columns: {df.columns.tolist()}")
                
                else:
                    required_cols = ['MatrixSize', 'ExecutionTime']
                    # Ensure all required columns exist
                    if all(col in df.columns for col in required_cols):
                        # Keep only rows with valid execution times
                        data[key] = df[df['ExecutionTime'].notna()]
                    else:
                        print(f"Warning: '{filename}' is missing required columns: {required_cols}")
                        print(f"Available columns: {df.columns.tolist()}")
                
            except Exception as e:
                print(f"Error loading {filepath}: {e}")
    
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
        # Filter for smaller matrix sizes to compare with Java
        cpp_line_small = cpp_line[cpp_line['MatrixSize'] <= 3000]
        plt.plot(cpp_line_small['MatrixSize'], cpp_line_small['ExecutionTime'], 'go-', linewidth=2, markersize=8, label='C++ Line')
    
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
        # Filter for smaller matrix sizes to compare with Java
        cpp_line_small = cpp_line[cpp_line['MatrixSize'] <= 3000]
        plt.semilogy(cpp_line_small['MatrixSize'], cpp_line_small['ExecutionTime'], 'go-', linewidth=2, markersize=8, label='C++ Line')
    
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
    """Create plots for L1 and L2 cache misses for C++ implementations"""
    plt.figure(figsize=(12, 8))
    
    # Extract relevant data
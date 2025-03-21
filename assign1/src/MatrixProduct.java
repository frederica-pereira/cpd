import java.util.Scanner;

public class MatrixMultiplication {
    
    public static void onMult(int m_ar, int m_br) {
        long startTime, endTime;
        double temp;
        int i, j, k;
        
        double[] pha = new double[m_ar * m_ar];
        double[] phb = new double[m_ar * m_ar];
        double[] phc = new double[m_ar * m_ar];
        
        // Initialize matrices
        for (i = 0; i < m_ar; i++) {
            for (j = 0; j < m_ar; j++) {
                pha[i * m_ar + j] = 1.0;
            }
        }
        
        for (i = 0; i < m_br; i++) {
            for (j = 0; j < m_br; j++) {
                phb[i * m_br + j] = (double)(i + 1);
            }
        }
        
        // Start timing
        startTime = System.nanoTime();
        
        // Matrix multiplication
        for (i = 0; i < m_ar; i++) {
            for (j = 0; j < m_br; j++) {
                temp = 0;
                for (k = 0; k < m_ar; k++) {
                    temp += pha[i * m_ar + k] * phb[k * m_br + j];
                }
                phc[i * m_ar + j] = temp;
            }
        }
        
        // End timing
        endTime = System.nanoTime();
        
        System.out.printf("Time: %.3f seconds\n", (endTime - startTime) / 1000000000.0);
        
        // Display 10 elements of the result matrix to verify correctness
        System.out.println("Result matrix: ");
        for (i = 0; i < 1; i++) {
            for (j = 0; j < Math.min(10, m_br); j++) {
                System.out.print(phc[j] + " ");
            }
        }
        System.out.println();
    }
    
    // Line x Line matrix multiplication
    public static void onMultLine(int m_ar, int m_br) {
        long startTime, endTime;
        int i, j, k;
        
        double[] pha = new double[m_ar * m_ar];
        double[] phb = new double[m_ar * m_ar];
        double[] phc = new double[m_ar * m_ar];
        
        // Initialize matrices
        for (i = 0; i < m_ar; i++) {
            for (j = 0; j < m_ar; j++) {
                pha[i * m_ar + j] = 1.0;
            }
        }
        
        for (i = 0; i < m_br; i++) {
            for (j = 0; j < m_br; j++) {
                phb[i * m_br + j] = (double)(i + 1);
            }
        }
        
        // Initialize result matrix
        for (i = 0; i < m_ar; i++) {
            for (j = 0; j < m_br; j++) {
                phc[i * m_ar + j] = 0.0;
            }
        }
        
        // Start timing
        startTime = System.nanoTime();
        
        // Line x Line matrix multiplication (i,k,j order)
        for (i = 0; i < m_ar; i++) {
            for (k = 0; k < m_ar; k++) {
                for (j = 0; j < m_br; j++) {
                    phc[i * m_ar + j] += pha[i * m_ar + k] * phb[k * m_br + j];
                }
            }
        }
        
        // End timing
        endTime = System.nanoTime();
        
        System.out.printf("Time: %.3f seconds\n", (endTime - startTime) / 1000000000.0);
        
        // Display 10 elements of the result matrix to verify correctness
        System.out.println("Result matrix: ");
        for (i = 0; i < 1; i++) {
            for (j = 0; j < Math.min(10, m_br); j++) {
                System.out.print(phc[j] + " ");
            }
        }
        System.out.println();
    }
    
    // Block x Block matrix multiplication
    public static void onMultBlock(int m_ar, int m_br, int bkSize) {
        long startTime, endTime;
        int i, j, k;
        int ii, jj, kk;
        
        double[] pha = new double[m_ar * m_ar];
        double[] phb = new double[m_ar * m_ar];
        double[] phc = new double[m_ar * m_ar];
        
        // Initialize matrices
        for (i = 0; i < m_ar; i++) {
            for (j = 0; j < m_ar; j++) {
                pha[i * m_ar + j] = 1.0;
            }
        }
        
        for (i = 0; i < m_br; i++) {
            for (j = 0; j < m_br; j++) {
                phb[i * m_br + j] = (double)(i + 1);
            }
        }
        
        // Initialize result matrix
        for (i = 0; i < m_ar; i++) {
            for (j = 0; j < m_br; j++) {
                phc[i * m_ar + j] = 0.0;
            }
        }
        
        // Start timing
        startTime = System.nanoTime();
        
        // Block matrix multiplication
        for (ii = 0; ii < m_ar; ii += bkSize) {
            for (kk = 0; kk < m_ar; kk += bkSize) {
                for (jj = 0; jj < m_br; jj += bkSize) {
                    // Process current block
                    for (i = ii; i < Math.min(ii + bkSize, m_ar); i++) {
                        for (k = kk; k < Math.min(kk + bkSize, m_ar); k++) {
                            for (j = jj; j < Math.min(jj + bkSize, m_br); j++) {
                                phc[i * m_ar + j] += pha[i * m_ar + k] * phb[k * m_br + j];
                            }
                        }
                    }
                }
            }
        }
        
        // End timing
        endTime = System.nanoTime();
        
        System.out.printf("Time: %.3f seconds\n", (endTime - startTime) / 1000000000.0);
        
        // Display 10 elements of the result matrix to verify correctness
        System.out.println("Result matrix: ");
        for (i = 0; i < 1; i++) {
            for (j = 0; j < Math.min(10, m_br); j++) {
                System.out.print(phc[j] + " ");
            }
        }
        System.out.println();
    }
    
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int op;
        int lin, col, blockSize;

        if (args.length >= 2) {
            int selection = Integer.parseInt(args[0]);
            int size = Integer.parseInt(args[1]);
            int blockSize = (args.length >= 3) ? Integer.parseInt(args[2]) : 0;

            switch (selection) {
                case 1:
                    onMult(size, size);
                    break;
                case 2:
                    onMultLine(size, size);
                    break;
                case 3:
                    onMultBlock(size, size, blockSize);
                    break;
            }
            return;
        }
        
        do {
            System.out.println("\n1. Multiplication");
            System.out.println("2. Line Multiplication");
            System.out.println("3. Block Multiplication");
            System.out.println("0. Exit");
            System.out.print("Selection?: ");
            op = scanner.nextInt();
            
            if (op == 0) {
                break;
            }
            
            System.out.print("Dimensions: lins=cols ? ");
            lin = scanner.nextInt();
            col = lin;
            
            switch (op) {
                case 1:
                    onMult(lin, col);
                    break;
                case 2:
                    onMultLine(lin, col);
                    break;
                case 3:
                    System.out.print("Block Size? ");
                    blockSize = scanner.nextInt();
                    onMultBlock(lin, col, blockSize);
                    break;
            }
            
        } while (op != 0);
        
        scanner.close();
    }
}
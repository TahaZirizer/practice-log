#include <iostream>
#include <vector>

using namespace std;

int main() {
    // Define two 2x2 matrices using vectors
    vector<vector<int>> matrixA = {{1, 2}, {3, 4}};
    vector<vector<int>> matrixB = {{5, 6}, {7, 8}};
    vector<vector<int>> result = {{0, 0}, {0, 0}};

    cout << "Multiplying Matrix A and Matrix B..." << endl;

    // Standard O(n^3) triple-nested loop for matrix multiplication
    for (int i = 0; i < 2; ++i) {
        for (int j = 0; j < 2; ++j) {
            for (int k = 0; k < 2; ++k) {
                result[i][j] += matrixA[i][k] * matrixB[k][j];
            }
        }
    }

    // Print the calculated result matrix
    cout << "Resulting Matrix:" << endl;
    for (int i = 0; i < 2; ++i) {
        for (int j = 0; j < 2; ++j) {
            cout << result[i][j] << " ";
        }
        cout << endl;
    }

    return 0;
}

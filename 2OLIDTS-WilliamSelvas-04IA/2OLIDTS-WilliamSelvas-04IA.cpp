// 2OLIDTS-WilliamSelvas-04IA.cpp : Este archivo contiene la función "main". La ejecución del programa comienza y termina ahí.
//

#include <iostream>
#include <iomanip>
#include <vector>
#include <limits>

struct Matrix {
    using Index = std::size_t;
    Index rows;
    Index cols;
    std::vector<std::vector<double>> data;

    Matrix(Index r, Index c) : rows(r), cols(c), data(r, std::vector<double>(c)) {}

    void read() {
        std::cout << "Ingrese " << (rows * cols) << " numeros (pueden ser con decimales).\n";
        for (Index i = 0; i < rows; ++i) {
            for (Index j = 0; j < cols; ++j) {
                std::cout << "Elemento [" << i << "] [" << j << "] : ";
                while (!(std::cin >> data[i][j])) {
                    std::cin.clear();
                    std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
                    std::cout << "Entrada no valida. Ingrese un numero valido para [" << i << "] [" << j << "] : ";
                }
            }
        }
    }

    void print(int precision = 2) const {
        std::cout << "\nMatriz " << rows << "x" << cols << " ingresada:\n";
        for (Index i = 0; i < rows; ++i) {
            for (Index j = 0; j < cols; ++j) {
                std::cout << std::fixed << std::setprecision(precision) << std::setw(8) << data[i][j];
            }
            std::cout << '\n';
        }
    }
};

int main() {
    Matrix m(3, 3);
    m.read();
    m.print(2);
    return 0;
}

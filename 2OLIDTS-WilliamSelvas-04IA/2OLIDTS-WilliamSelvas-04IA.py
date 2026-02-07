from dataclasses import dataclass, field
from typing import List


@dataclass
class Matrix:
    rows: int
    cols: int
    data: List[List[float]] = field(init=False)

    def __post_init__(self):
        self.data = [[0.0 for _ in range(self.cols)] for _ in range(self.rows)]

    def read(self) -> None:
        total = self.rows * self.cols
        print(f"Ingrese {total} números (pueden ser con decimales).")
        for i in range(self.rows):
            for j in range(self.cols):
                prompt = f"Elemento [{i}][{j}]: "
                while True:
                    s = input(prompt).strip()
                    try:
                        # aceptar formato con coma o punto
                        s = s.replace(',', '.')
                        value = float(s)
                        self.data[i][j] = value
                        break
                    except ValueError:
                        print("Entrada no válida. Ingrese un número flotante válido.")

    def __str__(self) -> str:
        lines = []
        for row in self.data:
            line = "".join(f"{v:8.2f}" for v in row)
            lines.append(line)
        return "\n".join(lines)


def build_from_iterable(rows: int, cols: int, values) -> Matrix:
    """Construye una matriz a partir de un iterable de valores (útil para pruebas)."""
    m = Matrix(rows, cols)
    it = iter(values)
    for i in range(rows):
        for j in range(cols):
            try:
                m.data[i][j] = float(next(it))
            except StopIteration:
                raise ValueError("No hay suficientes valores para llenar la matriz")
    return m


if __name__ == "__main__":
    m = Matrix(3, 3)
    m.read()
    print("\nMatriz 3x3 ingresada:")
    print(m)

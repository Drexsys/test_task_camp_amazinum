import random
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

MATRIX_SIZE = 26

COLORS = ['#CCCCCC', '#2D7D2D']
CMAP = ListedColormap(COLORS)

class Matrix:
    def __init__(self):
        self.matrix = [[random.choice([True, False]) for _ in range(MATRIX_SIZE)] for _ in range(MATRIX_SIZE)]

    def _is_still_alive(self, x, y, count_alive_neigh):
        if not self.matrix[y][x]:
            if count_alive_neigh == 3:
                self.matrix[y][x] = True
            return

        if count_alive_neigh < 2:
            self.matrix[y][x] = False

        elif count_alive_neigh > 3:
            self.matrix[y][x] = False

    def _check_cell_neighbors(self, x, y):
        count_alive_neigh = 0

        _y = y - 1 if y - 1 > -1 else 0
        while _y < y + 2 and _y < MATRIX_SIZE:
            _x = x - 1 if x - 1 > -1 else 0

            while _x < x + 2 and _x < MATRIX_SIZE:
                if _x == x and _y == y:
                    _x += 1
                    continue

                if self.matrix[_y][_x]:
                    count_alive_neigh += 1

                _x += 1
            _y += 1

        self._is_still_alive(x, y, count_alive_neigh)

    def run(self):
        for y in range(MATRIX_SIZE):
            for x in range(MATRIX_SIZE):
                self._check_cell_neighbors(x, y)

    def out_matrix(self, step):
        plt.figure(figsize=(8, 8))
        plt.title(step)
        plt.imshow(self.matrix, cmap=CMAP, interpolation='nearest')
        plt.grid(False)
        plt.axis('off')
        plt.tight_layout()

        plt.show()

    def out_print(self):
        for y in range(MATRIX_SIZE):
            row = ''

            for x in range(MATRIX_SIZE):
                row += str(1 if self.matrix[y][x] else 0) + ' '

            print(row)


def main():
    matrix = Matrix()

    matrix.out_matrix('Init matrix')

    print('Initial Matrix:')
    matrix.out_print()

    for i in range(20):
        matrix.run()
        matrix.out_matrix(('Step ' + str(i + 1)) if i != 19 else 'Final matrix')

    print('\nFinal Matrix:')
    matrix.out_print()

if __name__ == '__main__':
    main()

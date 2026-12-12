import numpy as np

class LightGrid:
    def __init__(self, rows: int = 1000, cols: int = 1000):
        """
        Initializes a grid in the shape of (rows, cols)
        with all lights off (0).
        """
        self._grid = np.zeros((rows, cols), dtype=np.int8)

    @property
    def lights_lit(self):
        return self._grid.sum()

    def turn_on(self, row, col):
        self._grid[row, col] = 1

    def turn_off(self, row, col):
        self._grid[row, col] = 0

    def toggle(self, row, col):
        self._grid[row, col] = int(not self._grid[row, col])

    def change_brightness(self, row, col, increment):
        if self._grid[row, col] + increment > 0:
            self._grid[row, col] += increment
        else:
            self._grid[row, col] = 0
    
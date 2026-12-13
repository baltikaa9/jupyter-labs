import numpy as np
from scipy.signal import correlate2d
from Cell2D import Cell2D

class Life(Cell2D):
    """Implementation of Conway's Game of Life."""
    kernel = np.array([[1, 1, 1],
                       [1,10, 1],
                       [1, 1, 1]])

    table = np.zeros(20, dtype=np.uint8)
    table[[3, 12, 13]] = 1

    def step(self):
        """Executes one time step."""
        c = correlate2d(self.array, self.kernel, mode='same')
        self.array = self.table[c]

    def load_rle(self, filename, row=0, col=0):
        with open(filename, 'r') as file:
            lines = file.readlines()
    
        data = ''
    
        for line in lines:
            line = line.strip()
    
            if line.startswith('#') or line.startswith('x'):
                continue
    
            data += line
    
        strings = []
        current = ''
        count = ''
        
        for char in data:
            if char.isdigit():
                count += char
                continue
        
            n = int(count) if count else 1
            count = ''
        
            if char == 'b':
                current += '0' * n
            elif char == 'o':
                current += '1' * n
            elif char == '$':
                strings.append(current)
                strings.extend([''] * (n - 1))
                current = ''
            elif char == '!':
                strings.append(current)
                break
        
        self.add_cells(row, col, *strings)
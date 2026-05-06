import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from minimax.minimax import minimax
from alpha_beta.alpha_beta import alpha_beta

values = [3, 5, 6, 9, 1, 2, 0, -1]

print("Minimax:", minimax(0, 0, True, values, 3))
print("Alpha-Beta:", alpha_beta(0, 0, float('-inf'), float('inf'), True, values, 3))

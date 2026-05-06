def alpha_beta(depth, node_index, alpha, beta, is_max, values, height):
    # Base case: leaf node
    if depth == height:
        return values[node_index]

    if is_max:
        best = float('-inf')

        for i in range(2):
            val = alpha_beta(depth + 1, node_index * 2 + i, alpha, beta, False, values, height)
            best = max(best, val)
            alpha = max(alpha, best)

            # Pruning
            if beta <= alpha:
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            val = alpha_beta(depth + 1, node_index * 2 + i, alpha, beta, True, values, height)
            best = min(best, val)
            beta = min(beta, best)

            # Pruning
            if beta <= alpha:
                break

        return best


# Test case
if __name__ == "__main__":
    values = [3, 5, 6, 9, 1, 2, 0, -1]
    height = 3

    result = alpha_beta(0, 0, float('-inf'), float('inf'), True, values, height)
    print("Optimal value:", result)

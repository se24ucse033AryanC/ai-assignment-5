def heuristic(value):
    # Simple evaluation function (you can improve this later)
    return value


def heuristic_alpha_beta(depth, node_index, alpha, beta, is_max, values, max_depth):
    # Stop early at max_depth → use heuristic
    if depth == max_depth:
        return heuristic(values[node_index])

    if is_max:
        best = float('-inf')

        for i in range(2):
            val = heuristic_alpha_beta(depth + 1, node_index * 2 + i, alpha, beta, False, values, max_depth)
            best = max(best, val)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            val = heuristic_alpha_beta(depth + 1, node_index * 2 + i, alpha, beta, True, values, max_depth)
            best = min(best, val)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best


# Test case
if __name__ == "__main__":
    values = [3, 5, 6, 9, 1, 2, 0, -1]

    # Notice max_depth is smaller than full tree height
    result = heuristic_alpha_beta(0, 0, float('-inf'), float('inf'), True, values, 2)

    print("Heuristic Optimal value:", result)

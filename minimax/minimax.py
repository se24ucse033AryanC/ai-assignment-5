def minimax(depth, node_index, is_max, values, height):
    # Base case: leaf node
    if depth == height:
        return values[node_index]

    # Maximizing player
    if is_max:
        return max(
            minimax(depth + 1, node_index * 2, False, values, height),
            minimax(depth + 1, node_index * 2 + 1, False, values, height)
        )

    # Minimizing player
    else:
        return min(
            minimax(depth + 1, node_index * 2, True, values, height),
            minimax(depth + 1, node_index * 2 + 1, True, values, height)
        )


# Run only when file is executed directly (not when imported)
if __name__ == "__main__":
    values = [3, 5, 6, 9, 1, 2, 0, -1]
    height = 3
    result = minimax(0, 0, True, values, height)
    print("Optimal value:", result)

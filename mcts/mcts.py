import math
import random

class Node:
    def __init__(self, state, parent=None):
        self.state = state
        self.parent = parent
        self.children = []
        self.visits = 0
        self.wins = 0

    def is_fully_expanded(self):
        return len(self.children) == len(self.state.get_moves())

    def best_child(self, c=1.4):
        choices = [
            (child.wins / (child.visits + 1e-6)) +
            c * math.sqrt(math.log(self.visits + 1) / (child.visits + 1e-6))
            for child in self.children
        ]
        return self.children[choices.index(max(choices))]


class GameState:
    def __init__(self, value):
        self.value = value

    def get_moves(self):
        return [1, 2]  # dummy moves

    def next_state(self, move):
        return GameState(self.value + move)

    def is_terminal(self):
        return self.value >= 10

    def get_reward(self):
        return 1 if self.value >= 10 else 0


def tree_policy(node):
    while not node.state.is_terminal():
        if not node.is_fully_expanded():
            return expand(node)
        else:
            node = node.best_child()
    return node


def expand(node):
    tried_states = [child.state.value for child in node.children]
    for move in node.state.get_moves():
        new_state = node.state.next_state(move)
        if new_state.value not in tried_states:
            new_node = Node(new_state, node)
            node.children.append(new_node)
            return new_node
    return node


def default_policy(state):
    while not state.is_terminal():
        move = random.choice(state.get_moves())
        state = state.next_state(move)
    return state.get_reward()


def backup(node, reward):
    while node is not None:
        node.visits += 1
        node.wins += reward
        node = node.parent


def mcts(root, iterations=500):
    for _ in range(iterations):
        node = tree_policy(root)
        reward = default_policy(node.state)
        backup(node, reward)
    return root.best_child(c=0)


# Test
if __name__ == "__main__":
    initial_state = GameState(0)
    root = Node(initial_state)

    best = mcts(root, 500)
    print("Best next state value:", best.state.value)


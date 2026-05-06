# AI Assignment 5 Report

## 1. Introduction
This project implements various Artificial Intelligence algorithms and concepts including search algorithms, probabilistic models, and real-world applications.

---

## 2. Minimax Algorithm
Minimax is a recursive algorithm used in decision-making and game theory.

- It assumes two players: maximizer and minimizer
- The goal is to maximize the minimum gain

Time Complexity: O(b^d)

---

## 3. Alpha-Beta Pruning
Alpha-Beta pruning improves minimax by removing unnecessary branches.

- Alpha: best value for maximizer
- Beta: best value for minimizer

Best Case: O(b^(d/2))  
Worst Case: O(b^d)

---

## 4. Heuristic Alpha-Beta
This is a depth-limited version of alpha-beta pruning.

- Uses evaluation (heuristic) function
- Faster but may not give optimal result

---

## 5. Monte Carlo Tree Search (MCTS)
MCTS uses random simulations to make decisions.

Steps:
1. Selection
2. Expansion
3. Simulation
4. Backpropagation

---

## 6. AI Travel Planner
A rule-based system that:
- Uses a knowledge base of cities, places, and food
- Provides recommendations based on user budget and interest

---

## 7. Knowledge Graph
A knowledge graph represents:
- Entities (nodes)
- Relationships (edges)

Example:
Hyderabad → has_place → Charminar

Tools:
- Neo4j
- Protégé

---

## 8. Bayesian Network
A probabilistic model using Directed Acyclic Graph (DAG).

Example:
Rain → Traffic

Formula:
P(T) = P(R)P(T|R) + P(¬R)P(T|¬R)

---

## 9. Conclusion
This project demonstrates the implementation of core AI algorithms along with practical applications such as travel planning and probabilistic reasoning.

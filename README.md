# Smart Parking Assistant

**CS313 — Artificial Intelligence Project**
Faculty of Computers and Informatics, Tanta University

- **Discussion number:** 32 (Team 14)
- **Team leader seat number:** 2024586

## Overview

Drivers waste time and fuel circling a crowded parking area looking for a free spot. The **Smart Parking Assistant** solves this by modelling the parking lot as an **8 × 10 weighted grid** and using **search algorithms** to guide the car from the entrance to the cheapest free parking spot — not just the nearest one. The system avoids traffic cells and prefers spots close to the mall gate, so the driver also walks less after parking.

The project includes a live Pygame simulation that runs seven search algorithms on the same problem and compares them side by side.

## How It Works

- The car starts at the entrance, position **(7, 0)**.
- The mall gate is at position **(0, 9)**.
- The car moves in four directions only: up, down, left, and right (no diagonal moves).
- The goal is to reach any free parking spot (`P`).

### Grid Symbols and Costs

| Symbol | Meaning | Cost to enter |
|---|---|---|
| `.` | Normal lane | 1 |
| `~` | Traffic cell | 4 |
| `P` | Free parking spot (goal) | 1 + 0.5 × distance to mall gate |
| `X` | Occupied / blocked cell | Cannot be entered |

The distance to the mall gate is the **Manhattan distance**: the row difference plus the column difference. The `0.5` is a weight we chose to balance driving cost against walking distance to the mall gate — each cell the driver walks costs half a driving cell.

**Example:** the spot at (6, 3) is |6 − 0| + |3 − 9| = 12 cells from the mall gate, so entering it costs 1 + 0.5 × 12 = 7.

## AI Technique

The project is **problem solving by search**. Seven algorithms are implemented and compared on the same grid:

- **Uninformed search:** BFS, DFS, DLS (Depth-Limited Search), IDS (Iterative Deepening Search), and UCS (Uniform Cost Search)
- **Informed search:** Greedy Best-First Search and A*

For Greedy and A*, the heuristic `h(n)` is the Manhattan distance from the current cell to the nearest free parking spot. A* expands nodes by `f(n) = g(n) + h(n)`, where `g(n)` is the cost so far.

## Results (Default Grid)

| Algorithm | Steps | Cost | Explored Nodes |
|---|---|---|---|
| BFS | 4 | 10.0 | 11 |
| DFS | 39 | 53.5 | 46 |
| DLS | 13 | 15.5 | 14 |
| IDS | 4 | 10.0 | 28 |
| UCS | 4 | 10.0 | 32 |
| Greedy | 4 | 10.0 | 6 |
| A* | 4 | 10.0 | 21 |

**Conclusion:** Greedy explored the fewest nodes (6) but is not guaranteed to find the cheapest spot. **A\* gives the best balance**: it guarantees the optimal cost (10.0) while exploring 21 nodes — 34% fewer than UCS (32).

## How to Run

### Requirements

- Python 3
- Pygame

Install Pygame:

```bash
pip install pygame
```

### Run the Simulation

From the project folder, run the main Python file:

```bash
python main.py
```

### Using the Simulation

1. Click an algorithm button (**BFS**, **DFS**, **DLS**, **IDS**, **UCS**, **Greedy**, or **A\***) to watch that algorithm search for a spot. The car then drives along the path it found.
2. Click **Compare All** to run all seven algorithms and fill in the comparison table (steps, cost, and explored nodes for each one).
3. Click **Random Traffic** to generate a harder case with a new traffic layout, then run an algorithm again.
4. Click **Reset** to return to the default grid.

## Project Files

- **Source code** — the Python/Pygame simulation (`ParkingProblem`, `run_search`, and the visual interface).
- **Slides** — the project presentation (`SMART_PARKING_ASSISTANT_7_Algorithms_videos_fixed.pptx`), including a short video for each algorithm.
- **README.md** — this file.

## Team — Who Built What

| Seat Number | Part |
|---|---|
| 2024514 | Introduction, problem, and the 8 × 10 grid |
| 2024522 | Solution, PEAS, and problem formulation |
| 2024586 | BFS + DFS (team leader) |
| 2024036 | DLS + IDS |
| 2024559 | UCS + Greedy |
| 2024412 | A* |
| 2024558 | Comparison, conclusion, demo, and Q&A |

## Future Improvements

1. **Real-time re-planning** — if a spot is taken while the car is moving, re-run A* from the car's new position.
2. **Multi-car coordination** — spot reservation so two cars are never sent to the same spot.
3. **Real sensors and a mobile app** — replace the fixed grid with live occupancy sensors, and send the route to the driver's phone.

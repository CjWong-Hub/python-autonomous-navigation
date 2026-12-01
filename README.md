# python-autonomous-navigation

A Python-based autonomous navigation project focused on developing fundamental skills in robotics, path planning, obstacle avoidance, and motion simulation. Built progressively to explore core algorithms and their applications in UAV autonomous navigation.

The project is a 2D simulator written with Pygame. The drone is modelled as a simple moving agent on a grid (no flight dynamics). The aim is a drone that plans a route with A*, follows it, and replans when moving obstacles block its path. It is a personal learning project, built in stages and documented as it progresses.

## Current status

**Stage 2 complete: A\* path planning.**

![Stage 2: A* path](Docs/Images/stage2_astar_path.png)

The simulator plans a collision-free route from the start cell (green) to the goal cell (yellow) on a 20 x 15 occupancy grid with static obstacles (grey), and draws the planned path in orange. The drone does not move along the path yet. If no route exists, the planner returns `None` and nothing is drawn.

## How the planner works

- The map is an occupancy grid: each cell is free or blocked.
- Moves are 4-directional (up, down, left, right), each costing 1.
- A* expands the cell with the lowest F = G + H first, using a priority queue (`heapq`). G is the steps taken so far, and H is the Manhattan distance to the goal.
- Each cell records the cell it was reached from, so the route is rebuilt backwards from the goal.
- Planning is separate from drawing: the planner only reads the map data.

## Earlier stages

Stage 1: static grid environment.

![Stage 1 environment](Docs/Images/stage1_environment.png)

## Roadmap

- [x] Stage 1: Grid environment and drone display
- [x] Stage 2: A* path planning
- [ ] Stage 3: Path following
- [ ] Stage 4: Dynamic obstacles
- [ ] Stage 5: Collision detection and replanning
- [ ] Stage 6: Testing, performance evaluation and documentation

## Requirements and how to run

- Python (tested with 3.11)
- Pygame

```text
pip install pygame
python Main.py
```

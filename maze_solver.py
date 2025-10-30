#!/usr/bin/env python3
"""
maze_solver.py
A Maze Pathfinder Visualizer using BFS and DFS.

Use:
    - Left click to draw walls 
    - Right click to remove walls
    - Middle click to set Start (S) and End (E)
    - Press 'B' for Breadth-First Search
    - Press 'D' for Depth-First Search
    - Press 'R' to reset
    - Press 'Q' to quit
"""

import pygame
import sys
from collections import deque

# --- Settings ---
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 30, 30
CELL_SIZE = WIDTH // COLS
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
GRAY = (180, 180, 180)
GREEN = (0, 255, 0)
RED = (255, 50, 50)
BLUE = (50, 50, 255)
YELLOW = (255, 255, 0)

pygame.init()
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🧭 Maze Pathfinder Visualizer")


# --- Helper Functions ---
def draw_grid():
    for i in range(ROWS):
        pygame.draw.line(WIN, GRAY, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE))
        pygame.draw.line(WIN, GRAY, (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT))


def draw_board(grid, path=None):
    WIN.fill(WHITE)
    for r in range(ROWS):
        for c in range(COLS):
            color = WHITE
            if grid[r][c] == "wall":
                color = BLACK
            elif grid[r][c] == "start":
                color = GREEN
            elif grid[r][c] == "end":
                color = RED
            elif grid[r][c] == "visited":
                color = BLUE
            pygame.draw.rect(WIN, color, (c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE - 1, CELL_SIZE - 1))

    if path:
        for r, c in path:
            pygame.draw.rect(WIN, YELLOW, (c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE - 1, CELL_SIZE - 1))

    draw_grid()
    pygame.display.update()


def get_clicked_pos(pos):
    x, y = pos
    row = y // CELL_SIZE
    col = x // CELL_SIZE
    return row, col


def get_neighbors(r, c):
    for dr, dc in [(0,1),(1,0),(-1,0),(0,-1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < ROWS and 0 <= nc < COLS:
            yield nr, nc


# --- Algorithms ---
def bfs(grid, start, end, draw_func):
    queue = deque([start])
    came_from = {start: None}
    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            break
        for nr, nc in get_neighbors(r, c):
            if grid[nr][nc] not in ("wall", "visited", "start"):
                grid[nr][nc] = "visited"
                came_from[(nr, nc)] = (r, c)
                queue.append((nr, nc))
        draw_func(grid)

    return reconstruct_path(came_from, start, end)


def dfs(grid, start, end, draw_func):
    stack = [start]
    came_from = {start: None}
    while stack:
        r, c = stack.pop()
        if (r, c) == end:
            break
        for nr, nc in get_neighbors(r, c):
            if grid[nr][nc] not in ("wall", "visited", "start"):
                grid[nr][nc] = "visited"
                came_from[(nr, nc)] = (r, c)
                stack.append((nr, nc))
        draw_func(grid)

    return reconstruct_path(came_from, start, end)


def reconstruct_path(came_from, start, end):
    path = []
    curr = end
    while curr and curr in came_from:
        path.append(curr)
        curr = came_from[curr]
    path.reverse()
    return path if path and path[0] == start else []


# --- Main Loop ---
def main():
    grid = [["empty" for _ in range(COLS)] for _ in range(ROWS)]
    start, end = None, None
    clock = pygame.time.Clock()

    running = True
    while running:
        clock.tick(FPS)
        draw_board(grid)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()

            if pygame.mouse.get_pressed()[0]:  # left click - add wall
                pos = pygame.mouse.get_pos()
                r, c = get_clicked_pos(pos)
                if grid[r][c] not in ("start", "end"):
                    grid[r][c] = "wall"

            elif pygame.mouse.get_pressed()[2]:  # right click - remove wall
                pos = pygame.mouse.get_pos()
                r, c = get_clicked_pos(pos)
                grid[r][c] = "empty"

            elif pygame.mouse.get_pressed()[1]:  # middle click - set start/end
                pos = pygame.mouse.get_pos()
                r, c = get_clicked_pos(pos)
                if not start:
                    start = (r, c)
                    grid[r][c] = "start"
                elif not end and (r, c) != start:
                    end = (r, c)
                    grid[r][c] = "end"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False
                    pygame.quit()
                    sys.exit()

                if event.key == pygame.K_r:
                    grid = [["empty" for _ in range(COLS)] for _ in range(ROWS)]
                    start, end = None, None

                if event.key == pygame.K_b and start and end:
                    print("Running BFS...")
                    path = bfs(grid, start, end, draw_board)
                    for node in path:
                        if node not in (start, end):
                            r, c = node
                            grid[r][c] = "path"
                            draw_board(grid, path)

                if event.key == pygame.K_d and start and end:
                    print("Running DFS...")
                    path = dfs(grid, start, end, draw_board)
                    for node in path:
                        if node not in (start, end):
                            r, c = node
                            grid[r][c] = "path"
                            draw_board(grid, path)


if __name__ == "__main__":
    main()

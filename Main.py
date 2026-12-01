# 2D UAV navigation simulator - Stage 2: A* in a static grid environment
# Shows how A* finds a path in a static occupancy grid map
import heapq
import pygame

CELL = 40
COLS = 20
ROWS = 15
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL

BACKGROUND = (30, 30, 30)
GRID_COLOR = (60, 60, 60)
OBSTACLE_COLOR = (120, 120, 120)
START_COLOR = (50, 200, 50)
GOAL_COLOR = (230, 200, 50)
DRONE_COLOR = (80, 160, 255)
PATH_COLOR=(240,140,60)

start = (2, 2)
goal = (17, 12)
obstacles = set()
for r in range(1, 15):
    obstacles.add((8, r))

def cell_center(col,row):
    return(col*CELL+CELL//2,row*CELL+CELL//2)

def get_neighbors(cell):
    col,row=cell
    candidates = [(col, row+1), (col - 1, row),
                  (col+1, row ), (col, row - 1)]
    neighbors=[]
    for c,r in candidates:
        if 0<=c<COLS and 0<=r<ROWS and (c,r) not in obstacles:
            neighbors.append((c,r))
    return neighbors

def heuristic(cell, goal):
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

def astar(start,goal):
    open_list=[]
    heapq.heappush(open_list,(heuristic(start,goal),start))
    came_from={start:None}
    g_cost={start:0}

    while open_list:
        f,current=heapq.heappop(open_list)

        if current == goal:
            break

        for neighbor in get_neighbors(current):
            new_g=g_cost[current]+1
            if neighbor not in g_cost or new_g<g_cost[neighbor]:
                g_cost[neighbor]=new_g
                came_from[neighbor]=current
                f_cost=new_g+heuristic(neighbor,goal)
                heapq.heappush(open_list,(f_cost,neighbor))

    if goal not in came_from:
        return None

    path=[]
    cell=goal
    while cell is not None:
        path.append(cell)
        cell=came_from[cell]
    path.reverse()
    return path


class Drone:
    def __init__ (self,col,row): 
        self.col=col
        self.row=row

    def draw(self,screen):
        center=cell_center(self.col,self.row) 
        pygame.draw.circle(screen,DRONE_COLOR,center,CELL//3) 

def draw_cell(screen,cell,color): 
    rect=pygame.Rect(cell[0]*CELL,cell[1]*CELL,CELL,CELL) 
    pygame.draw.rect(screen,color,rect)

def draw_grid(screen):
    for cols in range(COLS + 1):
        pygame.draw.line(screen, GRID_COLOR,(cols*CELL,0),(cols*CELL,HEIGHT))
    for rows in range(ROWS + 1):
        pygame.draw.line(screen, GRID_COLOR,(0,rows*CELL),(WIDTH,rows*CELL))

def draw_path(screen,path):
    if path is None:
        return
    for i in range(len(path)-1):
        a=path[i]
        b=path[i+1]
        pygame.draw.line(screen, PATH_COLOR,cell_center(a[0],a[1]),cell_center(b[0],b[1]),4)

def draw_world(screen,drone): 
    screen.fill(BACKGROUND)
    for cell in obstacles:
        draw_cell(screen,cell,OBSTACLE_COLOR) 
    draw_cell(screen,start,START_COLOR)
    draw_cell(screen,goal, GOAL_COLOR)
    draw_grid(screen)
    draw_path(screen,path)
    for drone in drones:
        drone.draw(screen)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("UAV Simulator")
clock = pygame.time.Clock()

drones = [Drone(start[0], start[1])]
path=astar(start,goal)
print("Path lenght (cells):", None if path is None else len(path))

running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    draw_world(screen,drones)
    #draw_world(screen,drone2)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
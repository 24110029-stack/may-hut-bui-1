# ==========================================
# SIMPLE REFLEX VACUUM AGENT
# Môi trường sàn nhà lý tưởng (không vật cản)
# ==========================================

import random
import time

# ==========================================
# Quy ước:
# 0 = sạch
# 1 = có bụi
# 2 = robot hút bụi
# ==========================================


# Hàm in môi trường
def print_board(board):

    for row in board:
        print(row)

    print()


# ==========================================
# Tìm vị trí robot
# ==========================================
def find_agent(board):

    for i in range(len(board)):
        for j in range(len(board[0])):

            if board[i][j] == 2:
                return i, j


# ==========================================
# Kiểm tra hướng hợp lệ
# ==========================================
def get_possible_moves(board):

    moves = []

    x, y = find_agent(board)

    m = len(board)
    n = len(board[0])

    # UP
    if x > 0:
        moves.append("U")

    # DOWN
    if x < m - 1:
        moves.append("D")

    # LEFT
    if y > 0:
        moves.append("L")

    # RIGHT
    if y < n - 1:
        moves.append("R")

    return moves


# ==========================================
# Di chuyển robot
# ==========================================
def move(board, action):

    x, y = find_agent(board)

    nx, ny = x, y

    # Xác định vị trí mới
    if action == "U":
        nx -= 1

    elif action == "D":
        nx += 1

    elif action == "L":
        ny -= 1

    elif action == "R":
        ny += 1

    # Di chuyển robot
    board[x][y] = 0
    board[nx][ny] = 2


# ==========================================
# Kiểm tra xung quanh có bụi không
# ==========================================
def find_nearby_dirt(board):

    x, y = find_agent(board)

    directions = {

        "U": (x - 1, y),
        "D": (x + 1, y),
        "L": (x, y - 1),
        "R": (x, y + 1)
    }

    for action, (nx, ny) in directions.items():

        if 0 <= nx < len(board) and 0 <= ny < len(board[0]):

            if board[nx][ny] == 1:
                return action

    return None


# ==========================================
# Simple Reflex Agent
# ==========================================
def simple_reflex_agent(board):

    x, y = find_agent(board)

    # Nếu robot đang đứng trên bụi
    if board[x][y] == 1:

        print("Action: SUCK")

        board[x][y] = 2

        return

    # Tìm bụi xung quanh
    dirt_action = find_nearby_dirt(board)

    # Nếu thấy bụi gần đó -> đi tới bụi
    if dirt_action:

        print("Detected nearby dirt")
        print("Chosen action:", dirt_action)

        move(board, dirt_action)

    else:
        # Không thấy bụi -> đi ngẫu nhiên
        moves = get_possible_moves(board)

        action = random.choice(moves)

        print("Possible moves:", moves)
        print("Chosen random action:", action)

        move(board, action)


# ==========================================
# Kiểm tra còn bụi không
# ==========================================
def has_dirt(board):

    for row in board:

        if 1 in row:
            return True

    return False


# ==========================================
# Môi trường lý tưởng
# ==========================================
board = [

    [0, 1, 0],
    [0, 2, 1],
    [1, 0, 0]

]


# ==========================================
# Chạy mô phỏng
# ==========================================

step = 1

print("INITIAL ENVIRONMENT\n")
print_board(board)

while has_dirt(board):

    print("STEP", step)

    simple_reflex_agent(board)

    print_board(board)

    time.sleep(1)

    step += 1

print("All dirt cleaned!")
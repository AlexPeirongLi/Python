import pygame
import math
from abc import ABC, abstractmethod
from save_system import SaveLoadSystem

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 255, 255)
PINK = (255, 105, 180)

Gravity = 0.6
Terminal_velocity = 12
Jump_velocity = -10
Simulation_Width  = 70   #width of simulated enemy for jump simulation
Simulation_Height = 70
Simulation_HorSpeed  = 3.0  #horizontal speed
Simulation_MaxFrames = 200 #frames to run the sim for

pygame.init()
vec = pygame.math.Vector2 #for camera allows maths operations with vectors
pygame.font.init()                   
FONT = pygame.font.SysFont(None, 35)  

LEVELS = {
    "Level1": { #entrance screen
        "player_spawn": {"x": 100, "y": 550},
        "platforms": {
            "p1": {"x": 0, "y": 200, "w": 200, "h": 200}, #C 
            "p2": {"x": 0, "y": 400, "w": 200, "h": 200},
            "p3": {"x": 0, "y": -220, "w": 20, "h": 1000},
            "p4": {"x": 320, "y": 200, "w": 50, "h": 200}, #A TOP
            "p5": {"x": 300, "y": 235, "w": 50, "h": 200},#A LEFT
            "p6": {"x": 280, "y": 270, "w": 50, "h": 200},
            "p7": {"x": 260, "y": 305, "w": 50, "h": 200},
            "p8": {"x": 240, "y": 340, "w": 50, "h": 200},
            "p9": {"x": 220, "y": 375, "w": 50, "h": 200},
            "p10": {"x": 200, "y": 410, "w": 50, "h": 200},
            "p11": {"x": 340, "y": 235, "w": 50, "h": 200},#A RIGHT
            "p12": {"x": 360, "y": 270, "w": 50, "h": 200},
            "p13": {"x": 380, "y": 305, "w": 50, "h": 200},
            "p14": {"x": 400, "y": 340, "w": 50, "h": 200},
            "p15": {"x": 420, "y": 375, "w": 50, "h": 200},
            "p16": {"x": 440, "y": 410, "w": 50, "h": 200},
            "p17": {"x": 260, "y": 340, "w": 160, "h": 200}, #A MIDDLE
            "p18": {"x": 500, "y": -220, "w": 20, "h": 1000}, #T BOTTOM
            "p19": {"x": 430, "y": 200, "w": 180, "h": 200}, #T TOP
            "p20": {"x": 670, "y": 200, "w": 200, "h": 200}, #C 
            "p21": {"x": 670, "y": 400, "w": 200, "h": 200},
            "p22": {"x": 670, "y": -220, "w": 20, "h": 1000},
            "p23": {"x": 870, "y": 200, "w": 200, "h": 200}, #R
            "p24": {"x": 870, "y": -220, "w": 20, "h": 1000},
            "p25": {"x": 890, "y": 330, "w": 50, "h": 200},#R RIGHT
            "p26": {"x": 940, "y": 365, "w": 50, "h": 200},
            "p27": {"x": 990, "y": 400, "w": 50, "h": 200},
            "p28": {"x": 870, "y": 300, "w": 200, "h": 200}, #R horizontal
            "p29": {"x": 1050, "y": 120, "w": 20, "h": 400}, #R straight
            "p30": {"x": 1100, "y": -220, "w": 20, "h": 1000},
            "p31": {"x": 1120, "y": 400, "w": 100, "h": 200}, 
            "p32": {"x": 1220, "y": -220, "w": 20, "h": 1000},
            "p33": {"x": 1270, "y": 220, "w": 200, "h": 200}, #S
            "p34": {"x": 1270, "y": 300, "w": 200, "h": 200},
            "p35": {"x": 1270, "y": 390, "w": 200, "h": 200},
            "p36": {"x": 1280, "y": 120, "w": 20, "h": 400}, #S VERT
            "p37": {"x": 1440, "y": 210, "w": 20, "h": 400},
            "p38": {"x": 1580, "y": 200, "w": 50, "h": 200}, #A TOP
            "p39": {"x": 1560, "y": 235, "w": 50, "h": 200},#A LEFT
            "p40": {"x": 1540, "y": 270, "w": 50, "h": 200},
            "p41": {"x": 1520, "y": 305, "w": 50, "h": 200},
            "p42": {"x": 1500, "y": 340, "w": 50, "h": 200},
            "p43": {"x": 1480, "y": 375, "w": 50, "h": 200},
            "p44": {"x": 1460, "y": 410, "w": 50, "h": 200},
            "p45": {"x": 1600, "y": 235, "w": 50, "h": 200},#A RIGHT
            "p46": {"x": 1620, "y": 270, "w": 50, "h": 200},
            "p47": {"x": 1640, "y": 305, "w": 50, "h": 200},
            "p48": {"x": 1660, "y": 340, "w": 50, "h": 200},
            "p49": {"x": 1680, "y": 375, "w": 50, "h": 200},
            "p50": {"x": 1700, "y": 410, "w": 50, "h": 200},
            "p51": {"x": 1520, "y": 340, "w": 160, "h": 200}, #A MIDDLE
            "p52": {"x": -80, "y": 520, "w": 2500, "h": 200}, #D
            "p53": {"x": 1770, "y": -50, "w": 20, "h": 800},
            "p54": {"x": 1770, "y": 400, "w": 50, "h": 200},
            "p55": {"x": 1810, "y": 365, "w": 50, "h": 200},
            "p56": {"x": 1830, "y": 330, "w": 50, "h": 200},
            "p57": {"x": 1810, "y": 295, "w": 50, "h": 200},
            "p58": {"x": 1770, "y": 260, "w": 50, "h": 200},
            "p59": {"x": 1900, "y": -350, "w": 20, "h": 1200}, #E
            "p60": {"x": 1900, "y": 220, "w": 160, "h": 200}, 
            "p61": {"x": 1900, "y": 300, "w": 160, "h": 200},
            "p62": {"x": 1900, "y": 390, "w": 160, "h": 200},
            "p63": {"x": 2070, "y": 200, "w": 200, "h": 200}, #R
            "p64": {"x": 2070, "y": -220, "w": 20, "h": 1000},
            "p65": {"x": 2090, "y": 330, "w": 50, "h": 200},#R RIGHT
            "p66": {"x": 2140, "y": 365, "w": 50, "h": 200},
            "p67": {"x": 2190, "y": 400, "w": 50, "h": 200},
            "p68": {"x": 2070, "y": 300, "w": 200, "h": 200}, #R horizontal
            "p69": {"x": 2250, "y": 120, "w": 20, "h": 400}, #R straight


        },
        "enemies": {},
        "goals": {
            "g1": {"x": 2230, "y": 600, "w": 20, "h": 20}
        },
    },

    
    "Level2": { #tutorial
        "player_spawn": {"x": 150, "y": 340},
        "platforms": {
            "p1": {"x": 100, "y": 350, "w": 200, "h": 200},  
            "p2": {"x": 280, "y": 220, "w": 200, "h": 200},
            "p3": {"x": 550, "y": 220, "w": 200, "h": 200},
            "p4": {"x": 800, "y": 220, "w": 200, "h": 200},
            "p5": {"x": 1000, "y": 0, "w": 200, "h": 200},
            "p6": {"x": 1450, "y": 300, "w": 200, "h": 200},
            "p7": {"x": 1070, "y": -730, "w": 20, "h": 1000},
            "p8": {"x": 1800, "y": 300, "w": 200, "h": 200},


        },
        "enemies": {

        },
        "goals": {
            "g1": {"x": 1900, "y": 300, "w": 20, "h": 20}
        },
    },
    "Level3": {
        "player_spawn": {"x": 150, "y": 340},
        "platforms": {
            "p1": {"x": 0, "y": 350, "w": 200, "h": 200},  
            "p2": {"x": 250, "y": 370, "w": 500, "h": 200},
            "p3": {"x": 400, "y": 110, "w": 10, "h": 500},
            "p4": {"x": 100, "y": 100, "w": 10, "h": 500},
        },
        "enemies": {
            "e3": {"x": 520, "y": 260, "type": "ranged"}
        },
        "goals": {
            "g1": {"x": 620, "y": 300, "w": 20, "h": 20}
        },
    },


    "Level4": {
        "player_spawn": {"x": 50, "y": 320},
        "platforms": {
            "p1": {"x": 0, "y": 420, "w": 800, "h": 250},
            "p2": {"x": 140, "y": 330, "w": 140, "h": 100},
            "p3": {"x": 340, "y": 270, "w": 140, "h": 100},
            "p4": {"x": 540, "y": 210, "w": 140, "h": 100},
            "p5": {"x": 300, "y": 120, "w": 10, "h": 120},
        },
        "enemies": {
            "e1": {"x": 300, "y": 300},
            "e2": {"x": 380, "y": 240},
            "e3": {"x": 580, "y": 180},
        },
        "goals": {
            "g1": {"x": 760, "y": 380, "w": 20, "h": 20}
        },
    },
}

save_sys = SaveLoadSystem(".pkl", "saves") #Load save file from folder "saves"
if save_sys.check_for_file("levels"): #if there is a save replaces level dictionary with one saved
    LEVELS = save_sys.load_data("levels")

#HELPERS
class PathNode:
    def __init__(self, x, y, platform, name):
        self.x = x
        self.y = y
        self.platform = platform #Which platform this node belongs to
        self.name = name

def Jump_Simulate(start_x, start_y, direction, platforms):
    hor_vel = direction * Simulation_HorSpeed
    vert_vel = Jump_velocity
    x = float(start_x)
    y = float(start_y)
    prev_bottom = y + Simulation_Height
    for z in range(Simulation_MaxFrames):
        x += hor_vel #update coords
        vert_vel += Gravity
        if vert_vel > Terminal_velocity:
            vert_vel = Terminal_velocity
        y += vert_vel
        test_left = int(x)
        test_top  = int(y)
        test_rect = pygame.Rect(test_left, test_top, Simulation_Width, Simulation_Height)
        cur_bottom = y + Simulation_Height
        for p in platforms:
            top = p.Hitbox_Rect.top
            box = p.Hitbox_Rect
            if vert_vel > 0 and prev_bottom <= top <= cur_bottom: #if falling and colliding with platform from above
                if test_rect.right > box.left and test_rect.left < box.right: #if horizontal overlap
                    return box #coords of landing
        prev_bottom = cur_bottom
    return None #if didnt land on platform

def build_path_nodes(platforms):
    nodes = [] #stores teleport coords for testign jumps left centre right
    plat_to_nodes = {} #dictionary maps platforms to their nodes left mid and right

    index = 0 #platform number
    for p in platforms:
        top = p.Hitbox_Rect.top
        left = p.Hitbox_Rect.left
        right = p.Hitbox_Rect.right
        stand_y = top - Simulation_Height
        left_node_x   = left
        center_node_x = (left + right) // 2 - Simulation_Width // 2
        right_node_x  = right - Simulation_Width
        base_name = "plat" + str(index)

        n_left   = PathNode(left_node_x, stand_y, p, base_name + "_L")
        n_center = PathNode(center_node_x, stand_y, p, base_name + "_C")
        n_right  = PathNode(right_node_x, stand_y, p, base_name + "_R")
        nodes_index = len(nodes)
        nodes.append(n_left)
        nodes.append(n_center)
        nodes.append(n_right)
        plat_to_nodes[p] = [nodes_index, nodes_index + 1, nodes_index + 2]
        index += 1
    return nodes, plat_to_nodes

def Reachability_Graph(platforms):
    nodes, plat_to_nodes = build_path_nodes(platforms)
    graph = {}
    for i in range(len(nodes)):
        graph[i] = []

    for p in plat_to_nodes: 
        indices = plat_to_nodes[p]
        if len(indices) == 3:
            a, b, c = indices[0], indices[1], indices[2] #add left centre right the connecting "nodes"
            graph[a].append(b) #make nodes on the same platform reachable
            graph[b].append(a)
            graph[b].append(c)
            graph[c].append(b)

    i = 0
    for n in nodes:
        centre_x = n.x + Simulation_Width * 0.5 #simulated enemy centre coord if teleported to the left right middle
        best_platform = None
        best_top = None

        for p in platforms: #find closest platform below the platform enemy standing on so algo knows they can drop onto it
            box = p.Hitbox_Rect
            if p == n.platform:
                continue
            if box.top <= n.platform.Hitbox_Rect.top:
                continue
            if box.left <= centre_x <= box.right:
                if (best_platform is None) or (box.top < best_top):
                    best_platform = p
                    best_top = box.top

        if best_platform is not None: #Which node on the platform found to be closest is the closest
            candidates = plat_to_nodes[best_platform]
            best_node_index = None
            best_distance = None
            for j in candidates:
                candidate_node = nodes[j] #left middle right
                candidate_center_x = candidate_node.x + Simulation_Width * 0.5
                difference_x = abs(candidate_center_x - centre_x)
                if (best_node_index is None) or (difference_x < best_distance):
                    best_node_index = j
                    best_distance = difference_x
            if best_node_index is not None:
                graph[i].append(best_node_index)
        i += 1

    i = 0
    directions = [-1, 1]
    for n in nodes:
        for direction in directions:
            landing_rect = Jump_Simulate(n.x, n.y, direction, platforms) #simulate jump left and right and all nodes on platform
            if landing_rect is None:
                continue
            landing_platform = None
            for p in platforms:
                if p.Hitbox_Rect == landing_rect: #if platform = the platform the simulation landed on
                    landing_platform = p
                    break
            if (landing_platform is None) or (landing_platform is n.platform):
                continue

            centre_x = n.x + Simulation_Width * 0.5
            candidates = plat_to_nodes[landing_platform]
            best_node_index = None
            best_distance = None
            for j in candidates:
                candidate_node = nodes[j]
                candidate_center_x = candidate_node.x + Simulation_Width * 0.5
                difference_x = abs(candidate_center_x - centre_x)
                if (best_node_index is None) or (difference_x < best_distance): #which node is horizontally closer
                    best_node_index = j
                    best_distance = difference_x
            if best_node_index is not None:
                graph[i].append(best_node_index)
        i += 1
    return nodes, graph

def Simulation_Centre(node):
    return node.x + Simulation_Width * 0.5, node.y + Simulation_Height * 0.5

def Closest_NodeIndex_toPoint(px, py, nodes):
    best_node_index = None
    best_distance = None
    i = 0
    for n in nodes:
        centrex, centrey = Simulation_Centre(n)
        differencex = centrex - px
        differencey = centrey - py
        total = (differencex * differencex + differencey * differencey) ** 0.5
        if best_node_index is None or total < best_distance:
            best_node_index = i
            best_distance = total
        i += 1
    return best_node_index

def heuristic_cost(currentnode_index, goalnode_index, nodes): #estimation faster as dont do fully pythagoras
    ax, ay = Simulation_Centre(nodes[currentnode_index]) #sim of enemy coords at these nodes
    bx, by = Simulation_Centre(nodes[goalnode_index])
    differencex = ax - bx
    differencey = ay - by
    return differencex**2 + differencey**2

def edge_cost(currentnode_index, goalnode_index, nodes):
    ax, ay = Simulation_Centre(nodes[currentnode_index])
    bx, by = Simulation_Centre(nodes[goalnode_index])
    differencex = ax - bx
    differencey = ay - by
    return (differencex**2 + differencey**2)**0.5

def astar_search(Startnode_Index, Goalnode_Index, graph, nodes):
    if Startnode_Index == Goalnode_Index:
        return [Startnode_Index]
    nodes_left = [Startnode_Index] #nodes waiting to be processed
    came_from = {} #maps visited node to the node it came from
    gn = {Startnode_Index: 0} #g(n) {index,distance}   heuristic cost == h(n)

    while nodes_left:
        #NEXT NODE TO EXPLORE
        best_nodeindex = nodes_left[0]
        fn = gn.get(best_nodeindex, 10**20) + heuristic_cost(best_nodeindex, Goalnode_Index, nodes) #gn.get get distance value of best_node if node doesnt exist return 10**20
        for n in nodes_left[1:]: #f(n) = g(n) + h(n) skip first node
            score = gn.get(n, 10**20) + heuristic_cost(n, Goalnode_Index, nodes)
            if score < fn:
                fn = score #select node with smalles total cost to travel down
                best_nodeindex = n #next node to explore
        
        #FIND PATH
        current = best_nodeindex
        if current == Goalnode_Index:
            path = [current]
            while current in came_from: #while key is current in came_from 
                current = came_from[current] #traverse back in graph to previous node
                path.append(current)
            path.reverse()
            return path #final path if found

        #FIND SHORTEST NEIGHBOUR (DO ACTUAL PROCESS OF A STAR)
        nodes_left.remove(current)
        for neighbor in graph.get(current, []): #index of nodes reachable from current node
            step_cost = edge_cost(current, neighbor, nodes) #actual distance between current and its neigbours
            neighbour_dist = gn.get(current, 10**20) + step_cost #distance need to get to current node + distance to neigbouring node
            if neighbour_dist < gn.get(neighbor, 10**20):
                came_from[neighbor] = current #if find new shortest distance to neighbour(node) set the record the node which leads to shortest path
                gn[neighbor] = neighbour_dist #new distance
                if neighbor not in nodes_left:#add neigbour to list to be explored again as either first contact or recalculate distances
                    nodes_left.append(neighbor)
    return [] #if no path found

def white_mask(img):
    return pygame.mask.from_threshold(img,(255, 255, 255, 255),(1, 1, 1, 255)) #if color is in the range (255, 255, 255, 255) +- (1, 1, 1, 255) it becomes a mask for attack collision

def world_mouse(camera): #position of mouse during camera movement
    mousex, mousey = pygame.mouse.get_pos()
    return mousex + camera.offset.x, mousey + camera.offset.y

def world_center(camera):
    width, height = pygame.display.get_surface().get_size() #window width/height
    return camera.offset.x + width// 2, camera.offset.y + height // 2 #world coords

def Select_Edge(platform, mousex, mousey):
    r = platform.Hitbox_Rect
    on_left   = abs(mousex - r.left)   <= clickleniency and r.top - clickleniency <= mousey <= r.bottom + clickleniency #how close need to be to select edge
    on_right  = abs(mousex - r.right)  <= clickleniency and r.top - clickleniency <= mousey <= r.bottom + clickleniency
    on_top    = abs(mousey - r.top)    <= clickleniency and r.left - clickleniency <= mousex <= r.right + clickleniency
    on_bottom = abs(mousey - r.bottom) <= clickleniency and r.left - clickleniency <= mousex <= r.right + clickleniency
    if on_left:
        return "left"
    if on_right:
        return "right"
    if on_top:
        return "top"
    if on_bottom:
        return "bottom"
    return None

def next_platform_key(level_name):
    d = LEVELS[level_name]["platforms"]  #platform names e.g. "p1" 
    n = 1
    found = False

    while found == False:  
        found = True
        for key in d.keys():
            if key == "p" + str(n):
                found = False
                n += 1
                break
    return "p" + str(n)

def sync_platform_to_level(level_name, plat): #write new plat into levels
    LEVELS[level_name]["platforms"][plat.level_key]["x"] = plat.platformleftx
    LEVELS[level_name]["platforms"][plat.level_key]["y"] = plat.platformtop
    LEVELS[level_name]["platforms"][plat.level_key]["w"] = plat.platformwidth
    LEVELS[level_name]["platforms"][plat.level_key]["h"] = plat.platformheight

def create_platform_at(level_name, x, y, w=200, h=200):
    key = next_platform_key(level_name)
    LEVELS[level_name]["platforms"][key] = {"x": int(x), "y": int(y), "w": int(w), "h": int(h)}
    p = Platform(int(x), int(y), int(w), int(h))
    p.level_key = key
    platforms.append(p) #add platform to list
    return p

def NextEnemy_Key(level_name):
    d = LEVELS[level_name]["enemies"] #enemy subdict
    n = 1
    found = False
    while found == False:
        found = True
        for key in d.keys():
            if key == "e" + str(n):
                found = False
                n += 1 #find number e.g. e3
                break
    return "e" + str(n)

def sync_enemy_to_level(level_name, enemy):
    LEVELS[level_name]["enemies"][enemy.level_key]["x"] = int(enemy.playerx)
    LEVELS[level_name]["enemies"][enemy.level_key]["y"] = int(enemy.playery)

def create_enemy_at(level_name, x, y, enemy_type):
    if enemy_type == "":
        enemy_type = "melee" #default == melee
    key = NextEnemy_Key(level_name)
    data = {}
    data["x"] = int(x)
    data["y"] = int(y)
    if enemy_type == "ranged":
        data["type"] = "ranged" #store type
    LEVELS[level_name]["enemies"][key] = data #add into level

    if enemy_type == "ranged":
        e = Ranged_Enemy(int(x), int(y), platforms)
    else:
        e = Melee_Enemy(int(x), int(y), platforms)

    e.level_key = key
    enemies.append(e)
    return e

def respawn_player():
    global player #set all stats to neutral
    player.playerx = player.spawn_x
    player.playery = player.spawn_y
    player.Player_Rect.topleft = player.Sprite_rect_pos()
    player.hor_velocity = 0 
    player.vert_velocity = 0 
    player.health = player.player_maxhp
    player.hurt_cooldown = player.hurt_cooldown_max
    player.cancel_grapple()

def Respawn():
    respawn_player()

def Switch_level(index):
    global current_level, platforms, player, enemies, goals, camera, follow, PATH_NODES, PATH_GRAPH
    current_level = index
    platforms, player, enemies, goals = load_level(Level_list[current_level])
    PATH_NODES, PATH_GRAPH = Reachability_Graph(platforms)
    camera = Camera(player)
    follow = Follow(camera, player)
    camera.setmethod(follow)

def Unlocked_levels():
    return unlocked_levels

def load_level(level_number):
    current_level = LEVELS[level_number]
    platforms = []
    for key in current_level["platforms"]:
        p = current_level["platforms"][key]
        new_platform = Platform(p["x"], p["y"], p["w"], p["h"])
        new_platform.level_key = key
        platforms.append(new_platform)

    playerspawn = current_level["player_spawn"]
    player = Player(playerspawn["x"], playerspawn["y"], platforms)
    player.Player_Rect.topleft = player.Sprite_rect_pos()
    player.spawn_x = playerspawn["x"]
    player.spawn_y = playerspawn["y"]

    enemies = []
    for key in current_level["enemies"]: 
        dataset = current_level["enemies"][key] #e.g. spawn coordinates etc
        type = dataset.get("type")
        if type == "ranged":
            new_enemy = Ranged_Enemy(dataset["x"], dataset["y"], platforms)
        else:
            new_enemy = Melee_Enemy(dataset["x"], dataset["y"], platforms)
        enemies.append(new_enemy)
    for e in enemies:
        e.Player_Rect.topleft = e.Sprite_rect_pos()

    goals = []
    for key in current_level["goals"]:
        g = current_level["goals"][key]
        goals.append(pygame.Rect(g["x"], g["y"], g["w"], g["h"]))
    return platforms, player, enemies, goals

def platform_below_player(player, platforms):
    feet_y = player.playery + player.SpriteHeight
    left   = player.playerx
    right  = player.playerx + player.SpriteWidth
    platform = None
    best_top = None
    for p in platforms:
        box = p.Hitbox_Rect
        if right > box.left and left < box.right: #hor overlap
            if box.top >= feet_y - 1:
                if platform is None or box.top < best_top:
                    platform = p
                    best_top = box.top
    return platform

def player_nav_point(player, platforms):
    centrex = player.playerx + player.SpriteWidth * 0.5
    p = platform_below_player(player, platforms)
    if p is None:
        centrey = player.playery + player.SpriteHeight * 0.5
    else:
        centrey = p.Hitbox_Rect.top - Simulation_Height  * 0.5
    return centrex, centrey

class Camera:
    def __init__(self, player):
        self.player = player
        self.offset = vec(0,0)
        self.offset_float = vec(0,0)
        self.Display_W, self.Display_H = pygame.display.get_surface().get_size()
        self.CONST = vec(-self.Display_W // 2 + player.SpriteWidth // 2, -self.Display_H // 2 + player.SpriteHeight // 2)

    def refresh_center(self):
        w, h = pygame.display.get_surface().get_size()
        self.Display_W = w
        self.Display_H = h 
        self.CONST.x = -w // 2 + self.player.SpriteWidth // 2
        self.CONST.y = -h // 2 + self.player.SpriteHeight // 2

    def setmethod(self, method):
        self.method = method
    
    def scroll(self):
        self.method.scroll()

class CamScroll(ABC):
    def __init__(self, camera,player):
        self.camera = camera
        self.player = player

    @abstractmethod   #if isnt filled tells program something went wrong
    def scroll(self):
        pass

class Follow(CamScroll):
    def __init__(self, camera, player):
        CamScroll.__init__(self, camera, player)

    def scroll(self):
        p = self.player.Player_Rect
        self.camera.offset_float.x += (p.x - self.camera.offset_float.x + self.camera.CONST.x)
        self.camera.offset_float.y += (p.y - self.camera.offset_float.y + self.camera.CONST.y)
        self.camera.offset.x, self.camera.offset.y = int(self.camera.offset_float.x), int(self.camera.offset_float.y)

class Border(CamScroll):
    def __init__(self, camera, player):
        CamScroll.__init__(self, camera, player)

    def scroll(self):
        p = self.player.Player_Rect
        self.camera.offset_float.x += (p.x - self.camera.offset_float.x + self.camera.CONST.x)
        self.camera.offset_float.y += (p.y - self.camera.offset_float.y + self.camera.CONST.y)
        self.camera.offset.x, self.camera.offset.y = int(self.camera.offset_float.x), int(self.camera.offset_float.y)

class Auto(CamScroll): #move independently of player
    def __init__(self,camera,player):
        CamScroll.__init__(self,camera,player)

    def scroll(self):
        self.camera.offset.x += 1

#THROUGH PLATFORMS CAN GO UNDERNEATH
class Platform:
    def __init__(self, platformleftx, platformtop, platformwidth, platformheight):
        self.platformleftx = platformleftx
        self.platformtop = platformtop
        self.platformwidth = platformwidth
        self.platformheight = platformheight
        #Platform
        self.Platform_Sprite = pygame.image.load("Platform.png").convert_alpha()
        self.Platform_Sprite = pygame.transform.scale(self.Platform_Sprite, (self.platformwidth, self.platformheight))
        self.Platform_Mask = pygame.mask.from_surface(self.Platform_Sprite)
        self.Drawn_Platform_Rect = self.Platform_Sprite.get_rect(topleft=(platformleftx, platformtop)) #Sets intial positon of platform
        #Border
        self.borderwidth = 10
        self.left_edge_rect = None
        self.right_edge_rect = None
        Collision_Sprite_Platform = self.Platform_Mask.get_bounding_rects()
        if Collision_Sprite_Platform:
            Collision_Sprite_Platform = Collision_Sprite_Platform[0] #in case nothing in list dont check 
        else:
            Collision_Sprite_Platform = pygame.Rect(0, 0, self.platformwidth, self.platformheight)
        self.Hitbox_Rect = pygame.Rect(self.Drawn_Platform_Rect.x + Collision_Sprite_Platform.x, self.Drawn_Platform_Rect.y + Collision_Sprite_Platform.y, Collision_Sprite_Platform.w, Collision_Sprite_Platform.h)
        #x coordinates where platform wants to be drawn + offset, offset = (how far inside the sprite the first visible pixel is)

    def Border_stop_y(self, x, w, platforms): #How tall border should be
        base_top = self.Hitbox_Rect.top
        leftsideofbar = x
        rightsideofbar = x+w
        closest_y = 0  #default stop position (top of world)

        for p in platforms:
            if p is self: #skip comparing platform to itself
                continue
            platformtocompare = p.Hitbox_Rect #checks if platform is above the current platform and horizontall overlaps
            if platformtocompare.bottom <= base_top and (rightsideofbar > platformtocompare.left and leftsideofbar < platformtocompare.right): 
                if platformtocompare.bottom > closest_y: #picks the platform closer to the y value of the platform
                    closest_y = platformtocompare.bottom
        return closest_y


    def draw(self, screen, offset, platforms):
        screen.blit(self.Platform_Sprite,(self.Drawn_Platform_Rect.x - offset.x, self.Drawn_Platform_Rect.y - offset.y)) #Draw platform sprite

        #LEFT BAR
        border_top = self.Hitbox_Rect.top
        left_x  = self.Hitbox_Rect.left
        right_x = self.Hitbox_Rect.right - self.borderwidth
        left_stop = self.Border_stop_y(left_x, self.borderwidth, platforms) #how far down the bar should extend
        left_h = max(0, border_top - left_stop) #height of bar
        if left_h > 0:
            self.left_edge_rect = pygame.Rect(left_x, border_top - left_h, self.borderwidth, left_h) #if bar height not 0 draw bar
            #pygame.draw.rect(screen, YELLOW,pygame.Rect(self.left_edge_rect.x - offset.x, self.left_edge_rect.y - offset.y, self.left_edge_rect.w, self.left_edge_rect.h)) #COMMENTED OUT 
        else:
            self.left_edge_rect = None

        #RIGHT BAR
        right_stop = self.Border_stop_y(right_x, self.borderwidth, platforms)
        right_h = max(0, border_top - right_stop)

        if right_h > 0:
            self.right_edge_rect = pygame.Rect(right_x, border_top - right_h, self.borderwidth, right_h)
            #pygame.draw.rect(screen, YELLOW,pygame.Rect(self.right_edge_rect.x - offset.x, self.right_edge_rect.y - offset.y, self.right_edge_rect.w, self.right_edge_rect.h))
        else:
            self.right_edge_rect = None

    def update_platform(self, x, y, width, height):
        width = max(Minimum_Plat_Width, int(width))
        height = max(Minimum_Plat_Height, int(height))
        self.platformleftx = int(x)
        self.platformtop   = int(y)
        self.platformwidth = width
        self.platformheight = height
        self.platformbottom = self.platformtop + self.platformheight
        self.platformrightx = self.platformleftx + self.platformwidth
        self.Platform_Sprite = pygame.transform.scale(pygame.image.load("Platform.png").convert_alpha(), (self.platformwidth, self.platformheight))
        self.Platform_Mask = pygame.mask.from_surface(self.Platform_Sprite)
        self.Drawn_Platform_Rect = self.Platform_Sprite.get_rect()
        self.Drawn_Platform_Rect.topleft = self.platformleftx, self.platformtop #update
        # recompute hitbox like __init__
        Collision_Sprite_Platform = self.Platform_Mask.get_bounding_rects()
        if Collision_Sprite_Platform:
            Collision_Sprite_Platform = Collision_Sprite_Platform[0]
        else:
            Collision_Sprite_Platform = pygame.Rect(0, 0, self.platformwidth, self.platformheight)
        self.Hitbox_Rect = pygame.Rect(self.Drawn_Platform_Rect.x + Collision_Sprite_Platform.x,self.Drawn_Platform_Rect.y + Collision_Sprite_Platform.y,Collision_Sprite_Platform.w,Collision_Sprite_Platform.h)

class Player:
    def __init__(self, playerx, playery, platforms):
        self.playerx = playerx
        self.playery = playery
        self.player_height = 50
        self.player_width = 10
        self.player_maxhp = 100
        self.health = 100
        self.hurt_cooldown = 0       #frames of invulnerability after being hit so no unfair/unreactable interactions
        self.hurt_cooldown_max = 20
        
        #MOVEMENT
        self.hor_velocity = 0
        self.vert_velocity = 0
        self.vert_velocity_max = 10
        self.platforms = platforms
        self.curr_plat = None
        self.touch_ground = True
        self.direction_facing = "right"
        self.aim_direction = "right"
        self.speed_cap = 5
        self.flying = False  #without it player will instantly change direction
        self.flying_vel_threshold = 2
        #Double Jump
        self.max_extra_jumps = 1          
        self.extra_jumps = self.max_extra_jumps  #how many extra jumps available
        #Double Jump Reliability
        self.jump_held = False  #ensures double jump only occurs when W is tapped not held
        self.jump_buffer_frames = 6
        self.jump_buffer_timer  = 0 
        self.coyote_frames = 6
        self.coyote_timer  = 0

        #ATTACKS
        self.occupied = False #if currently attacking cant attack again
        self.attack_cooldown = 0   # start ready
        self.attack_direction = "right" #locks attack direction
        self.Primary_width = 100
        self.Primary_height = 30
        self.Primary_damage = 20
        self.knockback_frames = 0                 
        self.knockback_speed = 7.5 
        self.attack_index = 0
        self.attack_anim_counter = 0
        self.attack_anim_max = 3   #frames per image for right/left
        self.attack_up_anim_max = 3
        self.attack_down_anim_max = 3
        self.Alreadyhit_enemies = []
        #GRAPPLER
        self.is_grappling = False         #Is grapple active                      
        self.grapple_extending = False    #Rope flying to enemy 
        self.grapple_pulling = False       #Rope attatched                  
        self.grapple_held = False         #Same logic as double jump only used when pressed once                      
        self.grapple_speed = 20            #Speed grapple shoots out          
        self.grapple_pull_speed = 10                             
        self.grapple_max_length = 700        #distance grapple can extend               
        self.grapple_start = vec(self.playerx, self.playery)       
        self.grapple_tip = vec(self.playerx, self.playery)     #end of rope position
        self.grapple_dir = vec(0, 0)            #direction of rope
        # Speed Scaling Grapple
        self.grapple_speed_scale = 0.10  
        self.grapple_max_mult   = 3.0     #multiplier cap
        self.grapple_speed_mult = 1.0     
        self.grapple_target = None  
        #Player Walk
        self.SpriteWidth = 70
        self.SpriteHeight = 70
        self.walk_right = []
        self.walk_left = []
        for i in range(8):
            # Right frames
            img_r = pygame.image.load("Player_Walk_Right_" + str(i) + ".png")
            img_r = img_r.convert_alpha()
            img_r = pygame.transform.scale(img_r, (self.SpriteWidth, self.SpriteHeight))
            self.walk_right.append(img_r)
            # Left frames
            img_l = pygame.image.load("Player_Walk_Left_" + str(i) + ".png")
            img_l = img_l.convert_alpha()
            img_l = pygame.transform.scale(img_l, (self.SpriteWidth, self.SpriteHeight))
            self.walk_left.append(img_l)
        #ATTACK Sprites
        self.attack_right_frames = []
        self.attack_right_masks  = []
        attack_sizes_right = [
            (55, 70),
            (175, 110),
            (175, 110),
            (175, 110),
            (175, 110),
            (175, 110),
        ]
        for i in range(6):
            img = pygame.image.load("Player_Attack_Right_" + str(i) + ".png").convert_alpha()
            w, h = attack_sizes_right[i]
            img = pygame.transform.scale(img, (w, h))
            self.attack_right_frames.append(img)
            self.attack_right_masks.append(white_mask(img))

        self.attack_left_frames = []
        self.attack_left_masks  = []
        attack_sizes_left = [
            (55, 70),
            (175, 110),
            (175, 110),
            (175, 110),
            (175, 110),
            (175, 110),
        ]
        for i in range(6):
            img = pygame.image.load(f"Player_Attack_Left_{i}.png").convert_alpha()
            w, h = attack_sizes_left[i]
            img = pygame.transform.scale(img, (w, h))
            self.attack_left_frames.append(img)
            self.attack_left_masks.append(white_mask(img))

        self.attack_up_right_frames = []
        self.attack_up_right_masks  = []
        attack_sizes_up_right = [
            (150, 152),
            (150, 152),
            (150, 152),
            (150, 152),
        ]
        for i in range(4):
            img = pygame.image.load("Attack_Up_Right_" + str(i) + ".png").convert_alpha()
            w, h = attack_sizes_up_right[i]
            img = pygame.transform.scale(img, (w, h))
            self.attack_up_right_frames.append(img)
            self.attack_up_right_masks.append(white_mask(img))

        self.attack_up_left_frames = []
        self.attack_up_left_masks  = []
        attack_sizes_up_left = [
            (150, 152),
            (150, 152),
            (150, 152),
            (150, 152),
        ]
        for i in range(4):
            img = pygame.image.load("Attack_Up_Left_" + str(i) + ".png").convert_alpha()
            w, h = attack_sizes_up_left[i]
            img = pygame.transform.scale(img, (w, h))
            self.attack_up_left_frames.append(img)
            self.attack_up_left_masks.append(white_mask(img))
        
        self.attack_down_right_frames = []
        self.attack_down_right_masks  = []
        attack_sizes_right_down = [
            (120, 147),
            (126, 188),
            (126, 188),
            (130, 152),
        ]
        for i in range(4):
            img = pygame.image.load("Attack_Down_Right_" + str(i) + ".png").convert_alpha()
            w, h = attack_sizes_right_down[i]
            img = pygame.transform.scale(img, (w, h))
            self.attack_down_right_frames.append(img)
            self.attack_down_right_masks.append(white_mask(img))

        self.attack_down_left_frames  = []
        self.attack_down_left_masks   = []
        attack_sizes_left_down = [
            (160, 147),
            (155, 190),
            (155, 190),
            (220, 145),
        ]
        for i in range(4):
            img = pygame.image.load("Attack_Down_Left_" + str(i) + ".png").convert_alpha()
            w, h = attack_sizes_left_down[i]
            img = pygame.transform.scale(img, (w, h))
            self.attack_down_left_frames.append(img)
            self.attack_down_left_masks.append(white_mask(img))

        #Attack Length
        self.num_attack_frames = len(self.attack_right_frames)

        #intialise as not set before first attack thrown and used in previous functions
        self.current_attack_rect = pygame.Rect(0, 0, 0, 0)
        self.current_attack_mask = None
        #GRAPPLE EXPLOSION
        self.explosion_frames = []
        self.explosion_masks  = []
        explosion_sizes = [
            (450, 450),
            (450, 450),
            (450, 450),
            (450, 450),
            (450, 450),
            (450, 450),
            (450, 450),
        ]
        for i in range(7):
            img = pygame.image.load("explosion_" + str(i) + ".png").convert_alpha()
            w, h = explosion_sizes[i]
            img = pygame.transform.scale(img, (w, h))
            self.explosion_frames.append(img)
            self.explosion_masks.append(pygame.mask.from_surface(img))

        self.explosion_playing = False
        self.explosion_index = 0
        self.explosion_anim_counter = 0
        self.explosion_anim_max = 4
        self.explosion_rect = pygame.Rect(0, 0, 0, 0)
        self.explosion_mask = None
        self.explosion_damage = 50
        self.explosion_Alreadyhit_enemies = []
        
        self.idle_right = self.walk_right[0]
        self.idle_left  = self.walk_left[0]
        self.walk_index = 0              #index of current animation frame
        self.walk_anim_counter = 0       #increments until == anim_max to switch sprites (speed of sprite loop)
        self.walk_anim_max = 7          #number of frames to wait
        self.Player_Mask = pygame.mask.from_surface(self.idle_right)
        self.Player_Rect = self.idle_right.get_rect()
        self.Player_Rect.topleft = self.Sprite_rect_pos()

    def Sprite_rect_pos(self):
        return self.playerx, self.playery

    def draw(self, screen, offset):
        moving_on_ground = (abs(self.hor_velocity) > 0.1) and self.touch_ground
        if moving_on_ground:
            self.walk_anim_counter += 1
            if self.walk_anim_counter >= self.walk_anim_max:
                self.walk_anim_counter = 0
                self.walk_index = (self.walk_index + 1) % len(self.walk_right)
            if self.direction_facing == "right":
                sprite = self.walk_right[self.walk_index]
            else:
                sprite = self.walk_left[self.walk_index]
        else:
            self.walk_anim_counter = 0 #if idle or in air keep on first frame
            self.walk_index = 0
            if self.direction_facing == "right":
                sprite = self.idle_right
            else:
                sprite = self.idle_left
        if not self.occupied: #if not attacking draw walking animation
            screen.blit(sprite, (self.playerx - offset.x, self.playery - offset.y))

        if self.occupied:
            self.draw_Primary(screen, offset)
        
        if self.is_grappling:
            playercentre_x = int(self.playerx + self.SpriteWidth * 0.5 - offset.x)
            playercentre_y = int(self.playery + self.SpriteHeight * 0.5 - offset.y)
            grapplex = int(self.grapple_tip.x - offset.x)
            grappley = int(self.grapple_tip.y - offset.y)
            pygame.draw.line(screen, WHITE, (playercentre_x, playercentre_y), (grapplex, grappley), 2)
        self.draw_explosion(screen, offset)

    def movement(self, keys):
        if keys[pygame.K_d]:           
            self.direction_facing = "right"   
        elif keys[pygame.K_a]:                    
            self.direction_facing = "left"   
        
        if keys[pygame.K_w]:                                 
            self.aim_direction = "up"                          
        elif keys[pygame.K_s] and not self.touch_ground:       
            self.aim_direction = "down"                       
        elif keys[pygame.K_a]:                                
            self.aim_direction = "left"                       
        elif keys[pygame.K_d]:                              
            self.aim_direction = "right"                    
        else:                                               
            self.aim_direction = self.direction_facing

        #GRAPPLE
        if self.grapple_pulling:      #If grapple has been attatched, player speed ignored so grapple constant speed    
            self.hor_velocity = 0                           
            self.vert_velocity = 0                    
            return                                       

        if self.knockback_frames > 0:                   
            self.knockback_frames -= 1       # ignore A/D and W/S during knockback         
            if self.touch_ground == False:             
                self.vert_velocity += Gravity           
                if self.vert_velocity > Terminal_velocity:
                    self.vert_velocity = Terminal_velocity
            return                                      

        if keys[pygame.K_d]:
            if self.hor_velocity <= 2 and self.flying == False:
                self.hor_velocity = 2
            elif self.hor_velocity <= self.speed_cap and self.flying == True:
                self.hor_velocity += 1.2
        
        if keys[pygame.K_a]:
            if self.hor_velocity >= -2 and self.flying == False:
                self.hor_velocity = -2
            elif self.hor_velocity >= -self.speed_cap and self.flying == True:
                self.hor_velocity -= 1.2
        
        if keys[pygame.K_s]:
            if self.touch_ground == False and self.vert_velocity_max >= self.vert_velocity:
                self.vert_velocity += 0.5

        #COYOTE JUMP
        w_down = keys[pygame.K_w]
        pressed_this_frame = (w_down and self.jump_held == False)

        if pressed_this_frame:
            self.jump_buffer_timer = self.jump_buffer_frames
        elif self.jump_buffer_timer > 0:
            self.jump_buffer_timer -= 1

        if self.touch_ground:   
            self.coyote_timer = self.coyote_frames #time available to ground jump when no longer on ground
        elif self.coyote_timer > 0:
            self.coyote_timer -= 1

        if self.jump_buffer_timer > 0 and (self.touch_ground or self.coyote_timer > 0): #ground jump even if not touching ground within coyote timer
            self.touch_ground = False
            self.vert_velocity = Jump_velocity
            self.extra_jumps = self.max_extra_jumps
            self.jump_buffer_timer = 0
            self.coyote_timer = 0
        #DOUBLE JUMP
        elif pressed_this_frame and self.touch_ground == False and self.extra_jumps > 0: 
            self.vert_velocity = Jump_velocity
            self.extra_jumps -= 1
            self.jump_buffer_timer = 0

        self.jump_held = w_down #updates if w being held down back to false when not being held down so only first input of W counted as only false for first input 
                            
        if self.touch_ground == False:
            self.vert_velocity += Gravity
            if self.vert_velocity > Terminal_velocity:
                self.vert_velocity = Terminal_velocity
            
        if abs(self.hor_velocity) > self.flying_vel_threshold:
            self.flying = True
        else:
            self.flying = False
        self.friction(keys)

    def friction(self, keys):  #needs friction so that the player does not keep on going when no keys are pressed
        if not (keys[pygame.K_a] or keys[pygame.K_d]) and self.flying == False: #this allows for players to bunnyhop does not affect player when in the air
            if self.hor_velocity > 0:
                self.hor_velocity -= 0.5
            elif self.hor_velocity < 0:
                self.hor_velocity += 0.5
            if abs(self.hor_velocity) < 0.5: # may get noninteger velocities
                self.hor_velocity = 0
    
    def Primary_attack(self, keys):
        if keys[pygame.K_k] and not self.occupied and self.attack_cooldown == 0:
            self.occupied = True
            self.attack_direction = self.aim_direction
            self.Alreadyhit_enemies = [] #reset
            if self.attack_direction in ("left", "right"):
                frames = len(self.attack_right_frames) #number of pictures in animation loop
                self.attack_frame = frames * self.attack_anim_max #numb frames stayed on each picture * numb of pictures
            elif self.attack_direction == "up":
                if self.direction_facing == "right":
                    frames = len(self.attack_up_right_frames)
                else:
                    frames = len(self.attack_up_left_frames)
                self.attack_frame = frames * self.attack_up_anim_max
            elif self.attack_direction == "down":
                if self.direction_facing == "right":
                    frames = len(self.attack_down_right_frames)
                else:
                    frames = len(self.attack_down_left_frames)
                self.attack_frame = frames * self.attack_down_anim_max
            else:
                frames = len(self.attack_right_frames)
                self.attack_frame = frames * self.attack_anim_max

            self.attack_index = 0
            self.attack_anim_counter = 0
            self.attack_cooldown = 30


    def Primarycooldown(self):
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1   #counts down cooldown
        if self.occupied:
            self.attack_frame -= 1  #counts down how long attack lingers
        if self.hurt_cooldown > 0:
            self.hurt_cooldown -= 1
        if self.occupied and self.attack_frame == 0:
            self.occupied = False
            self.attack_index = 0     #reset animation frame
            self.attack_anim_counter = 0
            self.Alreadyhit_enemies = []

    def draw_Primary(self, screen, offset):
        if not self.occupied:
            return

        # choose animation speed based on direction
        if self.attack_direction in ("left", "right"):  # split in case need to change later
            speed = self.attack_anim_max
        elif self.attack_direction == "up":
            speed = self.attack_up_anim_max
        elif self.attack_direction == "down":
            speed = self.attack_down_anim_max
        else:
            speed = None

        list_len = None
        if self.attack_direction in ("left", "right"):
            list_len = len(self.attack_right_frames)  # numb frames
        elif self.attack_direction == "up":
            if self.direction_facing == "right":  # up attack but also facing right
                list_len = len(self.attack_up_right_frames)
            else:
                list_len = len(self.attack_up_left_frames)
        elif self.attack_direction == "down":
            if self.direction_facing == "right":
                list_len = len(self.attack_down_right_frames)
            else:
                list_len = len(self.attack_down_left_frames)

        if speed != None and list_len != None:
            self.attack_anim_counter += 1
            if self.attack_anim_counter >= speed:  # speed = number of frames until picture is switched in animation
                self.attack_anim_counter = 0  # switched so reset
                self.attack_index = (self.attack_index + 1) % list_len

        centrex = self.playerx + self.SpriteWidth // 2
        centrey = self.playery + self.SpriteHeight // 2

        # CHOOSE sprite + set
        if self.attack_direction == "right":
            index  = self.attack_index % len(self.attack_right_frames)
            img  = self.attack_right_frames[index]
            mask = self.attack_right_masks[index]

        elif self.attack_direction == "left":
            index  = self.attack_index % len(self.attack_left_frames)
            img  = self.attack_left_frames[index]
            mask = self.attack_left_masks[index]

        elif self.attack_direction == "down":
            if self.direction_facing == "right":
                index  = self.attack_index % len(self.attack_down_right_frames)
                img  = self.attack_down_right_frames[index]
                mask = self.attack_down_right_masks[index]
            else:
                index  = self.attack_index % len(self.attack_down_left_frames)
                img  = self.attack_down_left_frames[index]
                mask = self.attack_down_left_masks[index]

        elif self.attack_direction == "up":
            if self.direction_facing == "right":
                index  = self.attack_index % len(self.attack_up_right_frames)
                img  = self.attack_up_right_frames[index]
                mask = self.attack_up_right_masks[index]
            else:
                index  = self.attack_index % len(self.attack_up_left_frames)
                img  = self.attack_up_left_frames[index]
                mask = self.attack_up_left_masks[index]
        else:
            return

        # POSITION
        if self.attack_direction == "right":
            attackx = centrex - 70
            attacky = centrey - img.get_height() // 2

        elif self.attack_direction == "left":
            attackx = centrex - img.get_width() + 70
            attacky = centrey - img.get_height() // 2

        elif self.attack_direction == "up":
            attackx = centrex - img.get_width() // 2
            attacky = centrey - img.get_height() + 40

        elif self.attack_direction == "down":
            attackx = centrex - img.get_width() // 2
            attacky = centrey - 50

        # draw and update rect/mask for collisions
        screen.blit(img, (attackx - offset.x, attacky - offset.y))
        self.current_attack_rect = img.get_rect()
        self.current_attack_rect.x = attackx
        self.current_attack_rect.y = attacky
        self.current_attack_mask = mask

    def Attack_Collision_Platform(self, plat):
        if (not self.occupied) or (self.current_attack_mask is None):
            return False
        offset = (plat.Drawn_Platform_Rect.x - self.current_attack_rect.x, plat.Drawn_Platform_Rect.y - self.current_attack_rect.y) #how far platform from attack
        overlap = self.current_attack_mask.overlap(plat.Platform_Mask, offset) #if atk mask placed distance of overlap away from player do they overlap
        return bool(overlap)

    def take_damage(self, attackdamage, direction):
        if self.hurt_cooldown > 0:
            return
        self.health -= attackdamage
        self.hurt_cooldown = self.hurt_cooldown_max
        #KNOCKBACK FROM DAMAGE
        if direction == "right":
            self.hor_velocity = self.knockback_speed
            self.knockback_frames = 10
        elif direction == "left":
            self.hor_velocity = -self.knockback_speed
            self.knockback_frames = 10
        elif direction == "down":
            self.vert_velocity = 12
            self.touch_ground = False
        elif direction == "up":
            self.vert_velocity = -12
            self.touch_ground = False

    def Platform_Collision_V(self, plat, previous_top):
        box = plat.Hitbox_Rect
        prev_top = previous_top
        prev_bottom = previous_top + self.SpriteHeight
        cur_top     = self.playery
        cur_bottom  = self.playery + self.SpriteHeight
        cur_left    = self.playerx
        cur_right   = self.playerx + self.SpriteWidth
        horizontal_overlap = (cur_right > box.left and cur_left < box.right)

        if self.vert_velocity > 0 and prev_bottom <= box.top <= cur_bottom and horizontal_overlap: #if player is falling a and is between box horizontally and vertically
            self.playery = box.top - self.SpriteHeight
            self.vert_velocity = 0
            self.touch_ground = True
            self.Player_Rect.topleft = (self.playerx, self.playery)
            return True

        if self.vert_velocity < 0 and prev_top >= box.bottom >= cur_top and horizontal_overlap:
            self.playery = box.bottom
            self.vert_velocity = 0
            self.touch_ground = False
            self.Player_Rect.topleft = (self.playerx, self.playery)
            return True
        return False

    def Platform_Collision_H(self, plat):
        box = plat.Hitbox_Rect
        prev_left   = self.playerx - self.hor_velocity
        prev_right  = prev_left + self.SpriteWidth
        cur_left    = self.playerx
        cur_right   = self.playerx + self.SpriteWidth
        cur_top     = self.playery
        cur_bottom  = self.playery + self.SpriteHeight
        vertical_overlap = (cur_bottom > box.top and cur_top < box.bottom)

        # moving right into wall
        if self.hor_velocity > 0 and vertical_overlap and prev_right <= box.left <= cur_right: #if player is not above or below wall and overlaps
            self.playerx = box.left - self.SpriteWidth
            self.hor_velocity = 0
            self.Player_Rect.topleft = (self.playerx, self.playery)
            return True

        # moving left into wall
        if self.hor_velocity < 0 and vertical_overlap and prev_left >= box.right >= cur_left: 
            self.playerx = box.right
            self.hor_velocity = 0
            self.Player_Rect.topleft = (self.playerx, self.playery)
            return True
        return False

    def Attack_Collision_Enemy(self, enemy):
        if (not self.occupied) or (self.current_attack_mask is None):
            return False
        offset = (enemy.Player_Rect.x - self.current_attack_rect.x, enemy.Player_Rect.y - self.current_attack_rect.y)
        overlap = self.current_attack_mask.overlap(enemy.Player_Mask, offset)
        return bool(overlap)
        
    def grapple_input(self, keys, enemies):
        if keys[pygame.K_l] and not self.grapple_held and not self.is_grappling and grapple_bar.ready(): #if L was already held and then pressed
            if len(enemies) == 0:                 #if there is no enemies exit check 
                self.grapple_held = keys[pygame.K_l]
                return 
            self.grapple_target = nearest_enemy(self, enemies) #updates target
            playercentre_x = self.playerx + self.SpriteWidth * 0.5
            playercentre_y = self.playery + self.SpriteHeight * 0.5
            enemycentre_x = self.grapple_target.playerx + self.grapple_target.SpriteWidth * 0.5  
            enemycentre_y = self.grapple_target.playery + self.grapple_target.SpriteHeight * 0.5  
            self.grapple_start.x = playercentre_x #updating coords
            self.grapple_start.y = playercentre_y
            self.grapple_tip.x = playercentre_x
            self.grapple_tip.y = playercentre_y
            d = vec(enemycentre_x - playercentre_x, enemycentre_y - playercentre_y) #distance vector from eneemy to player
            if d.length() == 0:
                self.grapple_held = keys[pygame.K_l]
                return                #if the enemy is exactly on player don't start grappling
            
            if d.length() > 0: #if there is distance between player and enemy
                self.grapple_dir = d.normalize() #direction of rope (ratio of x and y) prevenets this value from interfering in the speed of the grapple in (self.grapple_tip += self.grapple_dir * self.grapple_speed)
            else:                                  #only want grapple speed to modify the speed of grapple
                self.grapple_dir.x = 0  #if enemy and player on the same spot dont aim anywhere so grapple doesnt shoot as 0 multiplied by a number = 0
                self.grapple_dir.y = 0
            self.grapple_speed_mult = min(self.grapple_max_mult, 1.0 + self.grapple_speed_scale * ((self.hor_velocity**2 + self.vert_velocity**2) ** 0.5)) #grapple speed multiplied my speed of player (more smooth)
            self.is_grappling = True
            self.grapple_extending = True
            self.grapple_pulling = False
            grapple_bar.reset() #empty grapple guage after usage
        self.grapple_held = keys[pygame.K_l] #updates to be currently being held

    def grapple_update(self):  
        if self.is_grappling == False or self.grapple_target == None: 
            return           
        enemycentre_x = self.grapple_target.playerx + self.grapple_target.SpriteWidth * 0.5
        enemycentre_y = self.grapple_target.playery + self.grapple_target.SpriteHeight * 0.5

        if self.grapple_extending:                   
            self.grapple_tip += self.grapple_dir * self.grapple_speed #extend graple
            grapple_length_x = self.grapple_tip.x - self.grapple_start.x
            grapple_length_y = self.grapple_tip.y - self.grapple_start.y
            if (grapple_length_x*grapple_length_x + grapple_length_y*grapple_length_y) > (self.grapple_max_length * self.grapple_max_length):
                self.cancel_grapple()
                return
            elif self.grapple_target.Player_Rect.collidepoint(int(self.grapple_tip.x), int(self.grapple_tip.y)): #checks if grapple tip has entered the player rect
                self.grapple_extending = False
                self.grapple_pulling = True
                self.grapple_speed_mult = min(self.grapple_max_mult,1.0 + self.grapple_speed_scale * ((self.hor_velocity**2 + self.vert_velocity**2) ** 0.5))
                self.grapple_tip.x = enemycentre_x  # snap tip to enemy center while pulling
                self.grapple_tip.y = enemycentre_y
        elif self.grapple_pulling:                           
            playercentre_x = self.playerx + self.SpriteWidth * 0.5
            playercentre_y = self.playery + self.SpriteHeight * 0.5
            to_enemy = vec(enemycentre_x - playercentre_x, enemycentre_y - playercentre_y)
            dist2 = to_enemy.length()
            if dist2 <= 1: #if enemy and player basically same coords stop moving player
                to_enemy.update(0, 0)
            else:
                actualpullspeed = self.grapple_pull_speed * self.grapple_speed_mult
                to_enemy = to_enemy.normalize() * actualpullspeed                      #direction x speed
   
            self.playerx += to_enemy.x #move player towards enemy
            self.playery += to_enemy.y
            self.Player_Rect.topleft = (self.playerx, self.playery)
                
            if self.Player_Rect.colliderect(self.grapple_target.Player_Rect):
                self.cancel_grapple()
                self.start_explosion()

    def cancel_grapple(self):
        self.is_grappling = False
        self.grapple_extending = False
        self.grapple_pulling = False
        self.grapple_target = None

    def start_explosion(self):
        if len(self.explosion_frames) == 0:
            return
        self.explosion_playing = True
        self.explosion_index = 0
        self.explosion_anim_counter = 0
        self.explosion_Alreadyhit_enemies = []   #Reset

    def draw_explosion(self, screen, offset):
        if not self.explosion_playing:
            return

        self.explosion_anim_counter += 1
        if self.explosion_anim_counter >= self.explosion_anim_max:
            self.explosion_anim_counter = 0
            self.explosion_index += 1
            if self.explosion_index >= len(self.explosion_frames):
                self.explosion_playing = False
                return

        img  = self.explosion_frames[self.explosion_index]
        mask = self.explosion_masks[self.explosion_index]
        centrex = self.playerx + self.SpriteWidth // 2
        centrey = self.playery + self.SpriteHeight // 2
        draw_x = centrex - img.get_width() // 2
        draw_y = centrey - img.get_height() // 2
        #Update
        self.explosion_rect = img.get_rect()
        self.explosion_rect.x = draw_x
        self.explosion_rect.y = draw_y
        self.explosion_mask = mask

        screen.blit(img, (draw_x - offset.x, draw_y - offset.y))

    def damage_modifier(self):
        total_seconds = timer.get_total_seconds()
        if total_seconds <= 0:
            return 1
        deaths = death_counter.get()
        #Deaths per minute
        minutes = int(total_seconds) / 601
        rate = int(deaths) / minutes 
        #More death per time == less damage from enemies
        modifier = 1 / (1 + 0.5 * rate)
        #Prevent from doing near 0 damage
        if modifier < 0.25:
            modifier = 0.25
        return modifier

class Healthbar:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def draw(self, surface, current_hp, max_hp):
        ratio = current_hp / max_hp
        pygame.draw.rect(surface, RED, (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, GREEN, (self.x, self.y, self.width * ratio, self.height))

class Melee_Enemy(Player):
    def __init__(self, x, y, platforms):
        super().__init__(x, y, platforms)
        # Enemy Sprite Size
        self.SpriteWidth = 50
        self.SpriteHeight = 50
        self.walk_right = []
        self.walk_left  = []
        for i in range(4):
            # right frames
            img_r = pygame.image.load("Melee_Walk_Right_" + str(i) + ".png")
            img_r = img_r.convert_alpha()
            img_r = pygame.transform.scale(img_r, (self.SpriteWidth, self.SpriteHeight))
            self.walk_right.append(img_r)

            # left frames
            img_l = pygame.image.load("Melee_Walk_Left_" + str(i) + ".png")
            img_l = img_l.convert_alpha()
            img_l = pygame.transform.scale(img_l, (self.SpriteWidth, self.SpriteHeight))
            self.walk_left.append(img_l)

        self.idle_right = self.walk_right[0]
        self.idle_left  = self.walk_left[0]
        self.Player_Mask = pygame.mask.from_surface(self.idle_right)
        self.Player_Rect = self.idle_right.get_rect()
        self.walk_index = 0
        self.walk_anim_counter = 0
        self.walk_anim_max = 10

        # Aggro / movement
        self.patrol_speed = 1
        self.direction = 1  # 1 = right, -1 = left
        self.aggro_radius = 150
        self.chase_speed  = 3
        self.show_aggro = True
        self.aggro_active = False
        self.aggro_timer = 0
        self.aggro_duration_frames = 240
        self.current_path = []
        self.path_pointer = 0
        self.path_recalc_timer = 0
        self.path_recalc_interval = 30

        # Attack
        self.occupied = False
        self.attack_cooldown = 0
        self.attack_duration = 10
        self.attack_direction = "right"
        self.Primary_width = 100
        self.Primary_height = 30
        self.Primary_damage = 1
        self.is_ranged = False
        
        self.Enemy_Right_Attack = pygame.image.load("Attack_Right.png").convert_alpha()
        self.Enemy_Right_Attack = pygame.transform.scale(self.Enemy_Right_Attack, (self.Primary_width, self.Primary_height))
        self.Enemy_Attack_Right_Mask = pygame.mask.from_surface(self.Enemy_Right_Attack)
        self.Enemy_Attack_Right_Rect = self.Enemy_Right_Attack.get_rect()

        self.Enemy_Left_Attack = pygame.image.load("Attack_Left.png").convert_alpha() 
        self.Enemy_Left_Attack = pygame.transform.scale(self.Enemy_Left_Attack, (self.Primary_width, self.Primary_height)) 
        self.Enemy_Attack_Left_Mask = pygame.mask.from_surface(self.Enemy_Left_Attack) 
        self.Enemy_Attack_Left_Rect = self.Enemy_Left_Attack.get_rect()  

        self.Enemy_Down_Attack = pygame.image.load("Attack_Down.png").convert_alpha()
        self.Enemy_Down_Attack = pygame.transform.scale(self.Enemy_Down_Attack, (self.Primary_height, self.player_height))
        self.Enemy_Attack_Down_Mask = pygame.mask.from_surface(self.Enemy_Down_Attack)
        self.Enemy_Attack_Down_Rect = self.Enemy_Down_Attack.get_rect()

        self.Enemy_Up_Attack = pygame.image.load("Attack_Up.png").convert_alpha() 
        self.Enemy_Up_Attack = pygame.transform.scale(self.Enemy_Up_Attack, (self.Primary_height, self.player_height))
        self.Enemy_Attack_Up_Mask = pygame.mask.from_surface(self.Enemy_Up_Attack)
        self.Enemy_Attack_Up_Rect = self.Enemy_Up_Attack.get_rect()

        self.jump_speed = Jump_velocity
        self.jump_hspeed = Simulation_HorSpeed
        self.max_jump_sim_frames = Simulation_MaxFrames

        # Return-to-center
        self.returning_to_center = False
        self.return_target_x = 0.0
        self.center_tolerance = 6.0
        self.stuck_frames = 0
        self.stuck_frame_limit = 18
        self._last_x_for_stuck = float(x)

        # NEW: committed gap jump state
        self.is_gap_jumping = False
        self.jump_target_plat = None

    def draw(self, screen, offset):
        # Face the way we're actually moving / patrolling
        if self.direction > 0:
            self.direction_facing = "right"
        else:
            self.direction_facing = "left"

        moving_on_ground = (abs(self.hor_velocity) > 0.1) and self.touch_ground

        if moving_on_ground:
            self.walk_anim_counter += 1
            if self.walk_anim_counter >= self.walk_anim_max:
                self.walk_anim_counter = 0
                self.walk_index = (self.walk_index + 1) % len(self.walk_right)

            if self.direction_facing == "right":
                sprite = self.walk_right[self.walk_index]
            else:
                sprite = self.walk_left[self.walk_index]
        else: #if idle use first frame of walking animation
            self.walk_anim_counter = 0
            self.walk_index = 0
            if self.direction_facing == "right":
                sprite = self.idle_right
            else:
                sprite = self.idle_left
        screen.blit(sprite, (self.playerx - offset.x, self.playery - offset.y))

        # hp bar
        bar_w = self.SpriteWidth
        bar_h = 6
        x = self.playerx - offset.x
        y = self.playery - 10 - offset.y
        hp = max(0, min(self.health, self.player_maxhp))
        if self.player_maxhp > 0:
            ratio = hp / self.player_maxhp
        else:
            ratio = 0
        pygame.draw.rect(screen, RED,   (x, y, bar_w, bar_h))
        pygame.draw.rect(screen, GREEN, (x, y, int(bar_w * ratio), bar_h))

        # aggro radius
        if self.show_aggro:
            aggroradius_x = int(self.playerx + self.SpriteWidth // 2 - offset.x)
            aggroradius_y = int(self.playery + self.SpriteHeight // 2 - offset.y)
            pygame.draw.circle(screen, BLUE, (aggroradius_x, aggroradius_y), self.aggro_radius, 1)

        # attack sprite
        self.draw_Primary(screen, offset)

    def Start_return_to_center(self, cur_plat):
        self.returning_to_center = True
        self.return_target_x = cur_plat.Hitbox_Rect.centerx
        self.stuck_frames = 0
        self._last_x_for_stuck = self.playerx

    def Try_gap_jump(self, direction, cur_plat):
        if self.touch_ground == False:
            return False

        if direction < 0:
            start_x = self.playerx
        else:
            start_x = self.playerx + self.SpriteWidth - 1
        start_y = cur_plat.Hitbox_Rect.top - self.SpriteHeight

        landing_plat = self.Simulate_jump_path(start_x, start_y, direction)
        if landing_plat is None:
            return False
        if landing_plat is cur_plat:
            return False

        enemy_cx = self.playerx + self.SpriteWidth * 0.5
        land_cx = landing_plat.Hitbox_Rect.centerx
        if abs(land_cx - enemy_cx) < 10: #if the platforms are very close together dont jump e.g. one big platform made up of small platforms linked together
            return False

        self.vert_velocity = self.jump_speed #used in roam for jump
        self.hor_velocity  = direction * self.jump_hspeed
        self.touch_ground  = False
        self.is_gap_jumping = True
        self.jump_target_plat = landing_plat
        if direction > 0:
            self.direction = 1
        else:
            self.direction = -1
        return True

    def Simulate_jump_path(self, startingx, startingy, direction):
        hor_vel = direction * self.jump_hspeed
        vert_vel = self.jump_speed
        x = float(startingx)
        y = float(startingy)
        prev_bottom = y + self.SpriteHeight

        for z in range(self.max_jump_sim_frames): #simulate self.max_jump_sim_frames
            x += hor_vel
            vert_vel += Gravity
            if vert_vel > Terminal_velocity:
                vert_vel = Terminal_velocity
            y += vert_vel
            test_left = int(x)
            test_top  = int(y)
            test_rect = pygame.Rect(test_left, test_top, self.SpriteWidth, self.SpriteHeight)
            cur_bottom = y + self.SpriteHeight
            for p in self.platforms:
                top = p.Hitbox_Rect.top
                box = p.Hitbox_Rect
                if vert_vel > 0 and prev_bottom <= top <= cur_bottom:
                    if test_rect.right > box.left and test_rect.left < box.right:
                        return p #if land return which platform land on
            prev_bottom = cur_bottom
        return None

    def Attack_decide(self, player): 
        if self.attack_cooldown > 0 or self.occupied:
            return 
        enemycentre_x = self.playerx + self.SpriteWidth  * 0.5                   
        enemycentre_y = self.playery + self.SpriteHeight * 0.5                
        playercentre_x = player.playerx + player.SpriteWidth  * 0.5             
        playercentre_y = player.playery + player.SpriteHeight * 0.5             
        differencex = playercentre_x - enemycentre_x                                                 
        differencey = playercentre_y - enemycentre_y
        if (differencex*differencex + differencey*differencey) > (self.aggro_radius * self.aggro_radius):
            return                                                   
        horizontal_leniencyforvert = abs(differencex) <= 20                            
        if playercentre_y < enemycentre_y and horizontal_leniencyforvert:
            self.attack_direction = "up"                        
        elif playercentre_y > enemycentre_y and horizontal_leniencyforvert:
            self.attack_direction = "down"                         
        else:
            if differencex > 0:
                self.attack_direction = "right"
            else:
                self.attack_direction = "left"
        self.occupied = True
        self.attack_frame = self.attack_duration
        self.attack_cooldown = 40

    def Attackcooldown(self):  
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        if self.occupied:
            self.attack_frame -= 1
            if self.attack_frame <= 0:
                self.occupied = False

    def draw_Primary(self, screen, offset): 
        if not self.occupied:
            return
        if self.attack_direction == "right":
            ax = self.playerx + self.SpriteWidth
            ay = self.playery + (self.SpriteHeight // 4)
            screen.blit(self.Enemy_Right_Attack, (ax - offset.x, ay - offset.y))
            self.Enemy_Attack_Right_Rect.x = ax
            self.Enemy_Attack_Right_Rect.y = ay

        elif self.attack_direction == "left":
            ax = self.playerx - self.Primary_width
            ay = self.playery + (self.SpriteHeight // 4)
            screen.blit(self.Enemy_Left_Attack, (ax - offset.x, ay - offset.y))
            self.Enemy_Attack_Left_Rect.x = ax
            self.Enemy_Attack_Left_Rect.y = ay

        elif self.attack_direction == "down":
            ax = self.playerx + self.SpriteWidth / 4 - 0.5
            ay = self.playery + self.SpriteHeight
            screen.blit(self.Enemy_Down_Attack, (ax - offset.x, ay - offset.y))
            self.Enemy_Attack_Down_Rect.x = ax
            self.Enemy_Attack_Down_Rect.y = ay

        elif self.attack_direction == "up":
            ax = self.playerx + 12
            ay = self.playery - self.SpriteHeight * 2 - 2
            screen.blit(self.Enemy_Up_Attack, (ax - offset.x, ay - offset.y))
            self.Enemy_Attack_Up_Rect.x = ax
            self.Enemy_Attack_Up_Rect.y = ay

    def Standing_on_platform(self):
        feet_y = self.playery + self.SpriteHeight
        for p in self.platforms:
            box = p.Hitbox_Rect
            if self.playerx + self.SpriteWidth > box.left and self.playerx < box.right and abs(feet_y - box.top) <= 1:
                return p
        return None

    def Roam(self, player):
        if self.is_gap_jumping: #If in the middle of jump continue it
            self.playerx += self.hor_velocity
            self.Player_Rect.topleft = self.Sprite_rect_pos()
            for p in self.platforms:
                self.Platform_Collision_H(p)  
            self.Vert_update()

            if self.touch_ground: #when land, clear jump state
                self.is_gap_jumping = False
                self.jump_target_plat = None
            self.Attackcooldown()
            return

        enemycentre_x = self.playerx + self.SpriteWidth  * 0.5  
        enemycentre_y = self.playery + self.SpriteHeight * 0.5  
        playercentre_x = player.playerx + player.SpriteWidth  * 0.5  
        playercentre_y = player.playery + player.SpriteHeight * 0.5
        differencex = playercentre_x - enemycentre_x
        differencey = playercentre_y - enemycentre_y
        dist2 = differencex*differencex + differencey*differencey
        in_range_now = dist2 <= (self.aggro_radius * self.aggro_radius)

        if in_range_now:
            self.aggro_active = True
            self.aggro_timer = self.aggro_duration_frames
        elif self.aggro_active:
            if self.aggro_timer > 0:
                self.aggro_timer -= 1
            if self.aggro_timer <= 0:
                self.aggro_active = False
                self.current_path = []
                self.path_pointer = 0 #node enemy currently trying to walk towards

        in_aggro = self.aggro_active
        self.Attack_decide(player)
        cur_plat = self.Standing_on_platform() #platform enemy standing on
        #If player is airborn
        if in_aggro and player.touch_ground == False and cur_plat is not None:
            if playercentre_x > enemycentre_x: #keep chasing horizontally towards the player's x
                self.direction = 1
            else:
                self.direction = -1
            self.hor_velocity = self.chase_speed * self.direction
            self.playerx += self.hor_velocity
            self.Player_Rect.topleft = self.Sprite_rect_pos()
            for p in self.platforms:
                self.Platform_Collision_H(p)

            box = cur_plat.Hitbox_Rect
            min_x = box.left #only can walk to edge of platforms
            max_x = box.right - self.SpriteWidth
            if self.playerx < min_x:
                self.playerx = min_x
                self.hor_velocity = 0
            if self.playerx > max_x:
                self.playerx = max_x
                self.hor_velocity = 0
            self.Player_Rect.topleft = self.Sprite_rect_pos()
            self.Vert_update()
            self.Attackcooldown()
            return

        #Same platform chase
        same_platform = in_aggro and cur_plat is not None and player.curr_plat is not None and player.curr_plat is cur_plat
        if same_platform:
            if playercentre_x > enemycentre_x:
                self.direction = 1
            else:
                self.direction = -1
            self.hor_velocity = self.chase_speed * self.direction
            self.playerx += self.hor_velocity
            self.Player_Rect.topleft = self.Sprite_rect_pos()
            hit_wall = False
            for p in self.platforms:
                if self.Platform_Collision_H(p):
                    hit_wall = True
            if hit_wall:
                self.direction *= -1
            self.Vert_update()
            self.Attackcooldown()
            return

        # return-to-center
        if self.returning_to_center and cur_plat is not None:
            center_x = float(self.return_target_x)
            if (self.playerx + self.SpriteWidth * 0.5) < center_x:
                self.direction = 1
            else:
                self.direction = -1
            self.hor_velocity = self.patrol_speed * self.direction

            self.playerx += self.hor_velocity
            self.Player_Rect.topleft = self.Sprite_rect_pos()
            for p in self.platforms:
                self.Platform_Collision_H(p)
            self.Player_Rect.topleft = self.Sprite_rect_pos()

            if abs((self.playerx + self.SpriteWidth * 0.5) - center_x) <= self.center_tolerance:
                self.returning_to_center = False
                self.stuck_frames = 0

            if abs(self.playerx - self._last_x_for_stuck) < 0.1:
                self.stuck_frames += 1 
                if self.stuck_frames >= self.stuck_frame_limit:
                    self.returning_to_center = False
                    self.stuck_frames = 0
            else:
                self.stuck_frames = 0 
                self._last_x_for_stuck = self.playerx

            if not self.touch_ground:
                self.vert_velocity += Gravity
                if self.vert_velocity > Terminal_velocity:
                    self.vert_velocity = Terminal_velocity
            previous_top = self.playery
            self.playery += self.vert_velocity
            self.Player_Rect.topleft = self.Sprite_rect_pos()
            landed = False

            for p in self.platforms:
                if self.Platform_Collision_V(p, previous_top):
                    if self.vert_velocity == 0 and self.playery + self.SpriteHeight == p.Hitbox_Rect.top:
                        landed = True
            self.touch_ground = landed 
            if landed:
                self.vert_velocity = 0
            self.Attackcooldown()
            return
        use_path = False

        # A* pathfinding
        if in_aggro and len(PATH_NODES) > 0 and player.touch_ground: #when player on ground
            if self.path_recalc_timer > 0: #time between each path calculation so that enemy does not oscillate between paths
                self.path_recalc_timer -= 1
            need_new_path = False

            if len(self.current_path) == 0:
                need_new_path = True
            elif self.path_recalc_timer == 0:
                need_new_path = True
            
            if need_new_path:
                goalx, goaly = player_nav_point(player, self.platforms) #center x of player, y level of platform under
                start_index = Closest_NodeIndex_toPoint(enemycentre_x, enemycentre_y, PATH_NODES)
                goal_index  = Closest_NodeIndex_toPoint(goalx, goaly, PATH_NODES)
                new_path = astar_search(start_index, goal_index, PATH_GRAPH, PATH_NODES)

                if new_path:
                    self.current_path = new_path
                    self.path_pointer = 0
                    self.path_recalc_timer = self.path_recalc_interval
                else: #reset
                    self.current_path = []
                    self.path_pointer = 0

            if self.current_path and self.path_pointer < len(self.current_path): #not at end of path
                node_index = self.current_path[self.path_pointer]
                target_node = PATH_NODES[node_index]
                target_x, target_y = Simulation_Centre(target_node)

                if abs(enemycentre_x - target_x) < 4:
                    self.path_pointer += 1 #if close go to next node in path
                else:
                    use_path = True
                    if target_x > enemycentre_x:
                        self.direction = 1 #animation playing correctly
                    else:
                        self.direction = -1
                    self.hor_velocity = self.chase_speed * self.direction

        #if on same platform enemy and player original logic
        if not use_path:
            if in_aggro:
                if playercentre_x > enemycentre_x:
                    self.direction = 1
                else:
                    self.direction = -1
                self.hor_velocity = self.chase_speed * self.direction
            else:
                self.hor_velocity = self.patrol_speed * self.direction

        self.playerx += self.hor_velocity
        self.Player_Rect.topleft = self.Sprite_rect_pos()
        hit_wall = False
        for p in self.platforms:
            if self.Platform_Collision_H(p):
                hit_wall = True
        if hit_wall:
            self.direction *= -1

        #Turn back in roam when hit right edge enemy on plat if cant jump
        if cur_plat is not None and self.direction > 0 and cur_plat.right_edge_rect is not None and self.Player_Rect.colliderect(cur_plat.right_edge_rect):
            self.playerx = cur_plat.right_edge_rect.left - self.SpriteWidth
            self.Player_Rect.topleft = self.Sprite_rect_pos()
            player_to_right = (player.playerx + player.SpriteWidth * 0.5) > (self.playerx + self.SpriteWidth * 0.5)

            if in_aggro == True and player_to_right == True and self.touch_ground == True:
                if self.Try_gap_jump(+1, cur_plat) == False: #cant jump
                    self.Start_return_to_center(cur_plat)
            else:
                self.direction = -1

        #LEFT VER
        if cur_plat is not None and self.direction < 0 and cur_plat.left_edge_rect is not None and self.Player_Rect.colliderect(cur_plat.left_edge_rect):
            self.playerx = cur_plat.left_edge_rect.right
            self.Player_Rect.topleft = self.Sprite_rect_pos()
            player_to_left = (player.playerx + player.SpriteWidth * 0.5) < (self.playerx + self.SpriteWidth * 0.5)

            if in_aggro == True and player_to_left == True and self.touch_ground == True:
                if self.Try_gap_jump(-1, cur_plat) == False:
                    self.Start_return_to_center(cur_plat)
            else:
                self.direction = 1
        self.Vert_update()
        self.Attackcooldown()

    def Vert_update(self): #gravity collisons etc
        if not self.touch_ground:
            self.vert_velocity += Gravity
            if self.vert_velocity > Terminal_velocity:
                self.vert_velocity = Terminal_velocity

        previous_top = self.playery
        self.playery += self.vert_velocity
        self.Player_Rect.topleft = self.Sprite_rect_pos()

        landed = False
        for p in self.platforms:
            if self.Platform_Collision_V(p, previous_top):
                if self.vert_velocity == 0 and self.playery + self.SpriteHeight == p.Hitbox_Rect.top:
                    landed = True

        feet_y = self.playery + self.SpriteHeight
        for p in self.platforms:
            box = p.Hitbox_Rect
            horizontally_overlap = self.playerx + self.SpriteWidth > box.left and self.playerx < box.right
            if horizontally_overlap and abs(feet_y - box.top) <= 1:
                landed = True
                self.curr_plat = p
                break
        self.touch_ground = landed
        if self.touch_ground:
            self.vert_velocity = 0

class Ranged_Enemy(Melee_Enemy):
    def __init__(self, x, y, platforms):
        super().__init__(x, y, platforms)
        self.patrol_speed = 0.75
        self.chase_speed  = 1.15
        self.aggro_radius = 260 
        #LASER PROPERTIES
        self.is_ranged = True
        self.laser_state = "idle"  #not aiming
        self.laser_charge_frames   = int(0.50 * 60) #Telegraph duration
        self.laser_fire_frames     = int(0.15 * 60)
        self.laser_cooldown_frames = int(1.20 * 60)
        self.laser_timer = 0 #frame counter for the above states
        self.telegraph_width = 4
        self.laser_width     = 8
        self.laser_range     = 2000
        self.Primary_damage  = 15
        self._beam_p1 = None  #laser start world coordinate
        self._beam_p2 = None  #laser end world coordinate
        #Animation
        self.ray_right = []
        self.ray_left  = []
        ray_sizes = [
            (93, 82),
            (93, 82),
            (80, 80),
            (90, 90),
        ]
        for i in range(4):
            w, h = ray_sizes[i]
            img_r = pygame.image.load("Ray_Right_" + str(i) + ".png").convert_alpha()
            img_r = pygame.transform.scale(img_r, (w, h))
            self.ray_right.append(img_r)
            img_l = pygame.image.load("Ray_Left_" + str(i) + ".png").convert_alpha()
            img_l = pygame.transform.scale(img_l, (w, h))
            self.ray_left.append(img_l)
        self.ray_index = 0
        self.ray_anim_counter = 0
        self.ray_anim_max = 10
        self.ray_playing = False
        self.ray_direction = "right"

    def Laser_Collision(self, enemyx, enemyy, ratiox, ratioy, laser_range, player_rect, half_width):
        if abs(ratiox) >= abs(ratioy) and ratiox != 0:  #when calculating if close to 0 massive number not usable
            playerx = player_rect.centerx
            lengthalong = (playerx - enemyx) / ratiox
            if 0 <= lengthalong <= laser_range:  #check if player is in laser range
                ycoord = enemyy + ratioy * lengthalong  #find y coordinate of laser at player x coordinate
                if (player_rect.top - half_width) <= ycoord <= (player_rect.bottom + half_width):
                    return True
            return False
        else:
            if ratioy == 0:
                return False
            playery = player_rect.centery
            lengthalong = (playery - enemyy) / ratioy
            if 0 <= lengthalong <= laser_range:
                xcoord = enemyx + ratiox * lengthalong
                if (player_rect.left - half_width) <= xcoord <= (player_rect.right + half_width):
                    return True
            return False

    def Enemy_Center(self):
        return (self.playerx + self.SpriteWidth * 0.5, self.playery + self.SpriteHeight * 0.5)
    
    def Beam_Origin(self): #manually tweak origin
        if self.ray_direction == "right":
            ox = self.playerx + self.SpriteWidth + 10
            oy = self.playery + 20
        else:
            ox = self.playerx + 10
            oy = self.playery + 20
        return ox, oy
    
    def Lock_Direction(self, player):
        originx, originy = self.Beam_Origin()
        playercentrex = player.playerx + player.SpriteWidth  * 0.5
        playercentrey = player.playery + player.SpriteHeight * 0.5
        distance_difference_x = playercentrex - originx
        distance_difference_y = playercentrey - originy
        dist = (distance_difference_x*distance_difference_x + distance_difference_y*distance_difference_y) ** 0.5
        if dist == 0:
            dist = 1.0
        ratiox = distance_difference_x / dist
        ratioy = distance_difference_y / dist
        self._beam_p1 = (originx, originy)
        self._beam_p2 = (originx + ratiox * self.laser_range, originy + ratioy * self.laser_range)

    def Begin_Telegraph(self, player):
        self.Lock_Direction(player)
        self.laser_state = "telegraph"
        self.laser_timer = self.laser_charge_frames
        self.hor_velocity = 0
        enemyx, enemyy = self.Enemy_Center()
        playercentrex = player.playerx + player.SpriteWidth * 0.5
        if playercentrex >= enemyx:
            self.ray_direction = "right"
        else:
            self.ray_direction = "left"
        self.ray_playing = True
        self.ray_index = 0
        self.ray_anim_counter = 0

    def Begin_Firing(self):
        self.laser_state = "firing"
        self.laser_timer = self.laser_fire_frames

    def Begin_Cooldown(self):
        self.laser_state = "cooldown"
        self.laser_timer = self.laser_cooldown_frames

    def Laser_State_Update(self, player):
        if self.laser_state == "idle":
            enemyx, enemyy = self.Enemy_Center()
            playercentrex = player.playerx + player.SpriteWidth  * 0.5
            playercentrey = player.playery + player.SpriteHeight * 0.5
            differencex, differencey = (playercentrex - enemyx), (playercentrey - enemyy)
            if (differencex*differencex + differencey*differencey) ** 0.5 <= self.aggro_radius:  #if in attack radius
                self.Begin_Telegraph(player)

        if self.laser_timer > 0:
            self.laser_timer -= 1

        if self.laser_state == "telegraph":
            if self.laser_timer <= 0:
                self.Begin_Firing()
        elif self.laser_state == "firing":
            ex, ey = self.Enemy_Center()
            hit = self.Laser_Collision(enemyx=ex,enemyy=ey, ratiox=(self._beam_p2[0] - self._beam_p1[0]) / self.laser_range, ratioy=(self._beam_p2[1] - self._beam_p1[1]) / self.laser_range, laser_range=self.laser_range, player_rect=player.Player_Rect, half_width=self.laser_width * 0.5)
            if hit:
                differencex = self._beam_p2[0] - self._beam_p1[0]
                differencey = self._beam_p2[1] - self._beam_p1[1]
                if abs(differencex) >= abs(differencey):
                    if differencex > 0:
                        direction = "right"
                    else:
                        direction = "left"
                else:
                    if differencey > 0:
                        direction = "down"
                    else:
                        direction = "up"  
                dmg = int(self.Primary_damage * player.damage_modifier())
                player.take_damage(dmg, direction) #found most dominant direction to apply knockback


            if self.laser_timer <= 0:
                self.Begin_Cooldown()

        elif self.laser_state == "cooldown":
            if self.laser_timer <= 0:
                self.laser_state = "idle"

    def Roam(self, player):
        enemycentre_x = self.playerx + self.SpriteWidth  * 0.5  
        enemycentre_y = self.playery + self.SpriteHeight * 0.5  
        playercentre_x = player.playerx + player.SpriteWidth  * 0.5  
        playercentre_y = player.playery + player.SpriteHeight * 0.5
        differencex = playercentre_x - enemycentre_x
        differencey = playercentre_y - enemycentre_y
        in_aggro = (differencex*differencex + differencey*differencey) <= (self.aggro_radius * self.aggro_radius)
        cur_plat = self.Standing_on_platform()
        #Return to centre
        if self.returning_to_center == True and cur_plat is not None:
            center_x = float(self.return_target_x)
            if self.playerx + self.SpriteWidth * 0.5 < center_x: #if on left side of centre move right
                self.direction = 1
            else:
                self.direction = -1
            self.hor_velocity = self.patrol_speed * self.direction

            self.playerx += self.hor_velocity
            self.Player_Rect.topleft = self.Sprite_rect_pos()
            for p in self.platforms: #check for horizontal collision
                self.Platform_Collision_H(p)
            self.Player_Rect.topleft = self.Sprite_rect_pos()

            if abs((self.playerx + self.SpriteWidth * 0.5) - center_x) <= self.center_tolerance:
                self.returning_to_center = False #stop returning to centre once there
                self.stuck_frames = 0

            if abs(self.playerx - self._last_x_for_stuck) < 0.1: #if change in x minimal for multiple frames considered as stuck
                self.stuck_frames += 1
                if self.stuck_frames >= self.stuck_frame_limit:
                    self.returning_to_center = False
                    self.stuck_frames = 0
            else:
                self.stuck_frames = 0
                self._last_x_for_stuck = self.playerx

            self.Vert_update()
            self.Attackcooldown()
            return

        if in_aggro:
            if playercentre_x > enemycentre_x:
                self.direction = 1
            else:
                self.direction = -1
            self.hor_velocity = self.chase_speed * self.direction
        else:
            if self.direction > 0:
                self.direction_facing = "right"
            else:
                self.direction_facing = "left"
            self.hor_velocity = self.patrol_speed * self.direction

        self.playerx += self.hor_velocity
        self.Player_Rect.topleft = self.Sprite_rect_pos()
        hit_wall = False
        for p in self.platforms:
            if self.Platform_Collision_H(p):
                hit_wall = True
        if hit_wall:
            self.direction *= -1

        if cur_plat is not None: #if we know which platform enemy is on
            if self.direction > 0 and cur_plat.right_edge_rect != None and self.Player_Rect.colliderect(cur_plat.right_edge_rect): #if collide with right edge of platform
                self.playerx = cur_plat.right_edge_rect.left - self.SpriteWidth
                self.Player_Rect.topleft = self.Sprite_rect_pos()
                player_to_right = (player.playerx + player.SpriteWidth * 0.5) > (self.playerx + self.SpriteWidth * 0.5)
                if in_aggro and player_to_right and self.touch_ground: #if enemy is on the right edge of platform and player further right test jump
                    if self.Try_gap_jump(+1, cur_plat) == False:
                        self.Start_return_to_center(cur_plat)
                else:
                    self.direction = -1

            if self.direction < 0 and cur_plat.left_edge_rect and self.Player_Rect.colliderect(cur_plat.left_edge_rect):
                self.playerx = cur_plat.left_edge_rect.right
                self.Player_Rect.topleft = self.Sprite_rect_pos()
                player_to_left = (player.playerx + player.SpriteWidth * 0.5) < (self.playerx + self.SpriteWidth * 0.5)
                if in_aggro and player_to_left and self.touch_ground:
                    if self.Try_gap_jump(-1, cur_plat) == False: #dont jump if cant
                        self.Start_return_to_center(cur_plat)
                else:
                    self.direction = 1

        self.Vert_update()
        self.Attackcooldown()

    def draw(self, screen, offset):
        if (self.laser_state == "telegraph") or (self.laser_state == "firing" and self.ray_playing):
            if self.direction > 0:
                self.direction_facing = "right"
            else:
                self.direction_facing = "left"
            self.ray_anim_counter += 1
            if self.ray_anim_counter >= self.ray_anim_max:
                self.ray_anim_counter = 0
                self.ray_index += 1
                if self.ray_index >= len(self.ray_right):
                    self.ray_playing = False
                    self.ray_index = len(self.ray_right) - 1
            if self.ray_playing:
                if self.ray_direction == "right":
                    sprite = self.ray_right[self.ray_index]
                else:
                    sprite = self.ray_left[self.ray_index]
            else:
                if self.direction_facing == "right":
                    sprite = self.idle_right
                else:
                    sprite = self.idle_left
            screen.blit(sprite, (self.playerx - offset.x, self.playery - offset.y))
            #HP BAR
            bar_w = self.SpriteWidth
            bar_h = 6
            x = self.playerx - offset.x
            y = self.playery - 10 - offset.y
            hp = max(0, min(self.health, self.player_maxhp))
            if self.player_maxhp > 0:
                ratio = hp / self.player_maxhp
            else:
                ratio = 0
            pygame.draw.rect(screen, RED,   (x, y, bar_w, bar_h))
            pygame.draw.rect(screen, GREEN, (x, y, int(bar_w * ratio), bar_h))
            #AGGRO CIRCLE
            if self.show_aggro:
                aggroradius_x = int(self.playerx + self.SpriteWidth // 2 - offset.x)
                aggroradius_y = int(self.playery + self.SpriteHeight // 2 - offset.y)
                pygame.draw.circle(screen, BLUE, (aggroradius_x, aggroradius_y),self.aggro_radius, 1)
        else:
            #normal behavior - walk idle
            super().draw(screen, offset)
        #LASER
        if self.laser_state in ("telegraph", "firing") and self._beam_p1 is not None:
            screenwidth, screenheight = pygame.display.get_surface().get_size()
            overlay = pygame.Surface((screenwidth, screenheight), pygame.SRCALPHA)
            originx, originy = self.Beam_Origin()
            differencex = (self._beam_p2[0] - self._beam_p1[0]) / self.laser_range
            differencey = (self._beam_p2[1] - self._beam_p1[1]) / self.laser_range
            self._beam_p1 = (originx, originy)
            self._beam_p2 = (originx + differencex * self.laser_range,originy + differencey * self.laser_range)
            s1 = (int(self._beam_p1[0] - offset.x), int(self._beam_p1[1] - offset.y))
            s2 = (int(self._beam_p2[0] - offset.x), int(self._beam_p2[1] - offset.y))
            if self.laser_state == "telegraph":
                alpha = 110
                vis_width = self.telegraph_width #more transparent
            else:#laser shot
                alpha = 220
                vis_width = self.laser_width
            pygame.draw.line(overlay, (PINK[0], PINK[1], PINK[2], alpha), s1, s2, vis_width)
            screen.blit(overlay, (0, 0))

def nearest_enemy(player, enemies):
    if len(enemies) == 0:
        return None
    playerx_centre = player.playerx + player.SpriteWidth * 0.5
    playery_centre = player.playery + player.SpriteHeight * 0.5  
    closestenemy = None 
    best_totdistance = None  
    for x in enemies:  
        enemycentrex = x.playerx + x.SpriteWidth * 0.5  
        enemycentrey = x.playery + x.SpriteHeight * 0.5  
        distancex = enemycentrex - playerx_centre 
        distancey = enemycentrey - playery_centre 
        totdistance = (distancex**2 + distancey**2) ** 0.5
        should_update = False
        if closestenemy is None:
            should_update = True
        else:
            if totdistance < best_totdistance:
                should_update = True
        if should_update:
            closestenemy = x
            best_totdistance = totdistance
    return closestenemy 

class Grapple_Charge_Bar:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width  = width
        self.height = height
        self.charge = 0.0
        self.max_charge = 100.0

        self.speed_threshold = 6.0   #Min speed to build charge
        self.fill_rate  = 3
        self.decay_rate = 0.7
        # hold at full
        self.full_hold_frames = 3 * 60
        self.full_hold_timer  = 0

    def update(self, hor_vel, vert_vel):
        speed = (hor_vel*hor_vel + vert_vel*vert_vel) ** 0.5
        if speed >= self.speed_threshold:
            self.charge += self.fill_rate
            if self.charge >= self.max_charge:
                self.charge = self.max_charge
                self.full_hold_timer = 0  #Reset hold timer when just hit full
        else:
            if self.charge >= self.max_charge:
                if self.full_hold_timer < self.full_hold_frames:
                    self.full_hold_timer += 1
                else:
                    self.charge -= self.decay_rate
            else:
                self.charge -= self.decay_rate

        if self.charge < 0.0:
            self.charge = 0.0
        if self.charge > self.max_charge:
            self.charge = self.max_charge

    def reset(self):
        self.charge = 0.0
        self.full_hold_timer = 0

    def ready(self):
        if self.charge >= self.max_charge:
            return True
        else:
            return False

    def draw(self, surface):
        ratio = self.charge / self.max_charge
        pygame.draw.rect(surface, (80, 80, 80),(self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, BLUE,(self.x, self.y, int(self.width * ratio), self.height))


class PauseMenu:
    def __init__(self, manager):
        self.manager = manager
        self.is_open = False
        self.panel_width= 520
        self.panel_height = 360

    def open(self):
        self.is_open = True

    def close(self):
        self.is_open = False

    def Screen_size(self):
        return pygame.display.get_surface().get_size()

    def Dim(self, alpha): #dims background
        overlay = pygame.Surface(self.Screen_size(), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, alpha))
        return overlay

    def get_pause_panel_rect(self):  # returns the centered grey panel for initial pause menu
        screenwidth, screenheight = self.Screen_size()
        return pygame.Rect((screenwidth - self.panel_width)//2, (screenheight - self.panel_height)//2, self.panel_width, self.panel_height)

    def Pause_buttons(self):  # computes the three button rects
        panel = self.get_pause_panel_rect()
        button_width = 220
        button_height = 48
        gap = 12
        total_h = 3*button_height + 2*gap
        buttonleftx = panel.x + (panel.w - button_width)//2 #calculation so button in centre
        fistbutton_topy = panel.y + (panel.h - total_h)//2
        levelselect = pygame.Rect(buttonleftx, fistbutton_topy, button_width, button_height)
        controls = pygame.Rect(buttonleftx, fistbutton_topy + button_height + gap, button_width, button_height)
        restart = pygame.Rect(buttonleftx, fistbutton_topy + 2*(button_height + gap), button_width, button_height)
        return levelselect, controls, restart

    def get_pause_levelselect_button_rect(self):
        return self.Pause_buttons()[0]
    
    def get_pause_controls_button_rect(self):
        return self.Pause_buttons()[1]
    
    def get_pause_restart_button_rect(self):
        return self.Pause_buttons()[2]

    def draw(self, screen):
        overlay = self.Dim(160)
        screen.blit(overlay, (0, 0)) #draw image over the other

        panel = self.get_pause_panel_rect()
        pygame.draw.rect(screen, (80, 80, 80), panel) #grey menu
        pygame.draw.rect(screen, WHITE, panel, 2) #white outline

        title = FONT.render("Paused", True, WHITE)
        screen.blit(title, (panel.x + 24, panel.y + 18)) #paste Paused in button

        mousex, mousey = pygame.mouse.get_pos()
        button1 = self.get_pause_levelselect_button_rect()
        button2 = self.get_pause_controls_button_rect()
        button_rs  = self.get_pause_restart_button_rect()
        hovered_1 = button1.collidepoint(mousex, mousey) #which button currently mouse ontop
        hovered_ct = button2.collidepoint(mousex, mousey)
        hovered_rs = button_rs.collidepoint(mousex, mousey)

        #Level Select
        if hovered_1: #if hovered light grey box
            color = (110, 110, 110)
            text_color = WHITE
        else:
            color = (90, 90, 90)
            text_color = (220, 220, 220)
        pygame.draw.rect(screen, color, button1)         #draw box first
        pygame.draw.rect(screen, WHITE, button1, 2)              #white outline
        label1 = FONT.render("Level Select", True, text_color)   #then text
        width1, height1 = label1.get_size()
        screen.blit(label1, (button1.x + (button1.w - width1)//2,button1.y + (button1.h - height1)//2))

        # Controls
        if hovered_ct:
            color = (110, 110, 110)
            text_color = WHITE
        else:
            color = (90, 90, 90)
            text_color = (220, 220, 220)
        pygame.draw.rect(screen, color, button2)
        pygame.draw.rect(screen, WHITE, button2, 2)
        label2 = FONT.render("Controls", True, text_color)
        width2, height2 = label2.get_size()
        screen.blit(label2, (button2.x + (button2.w - width2)//2,button2.y + (button2.h - height2)//2))

        # Restart
        if hovered_rs:
            color = (110, 110, 110)
            text_color = WHITE
        else:
            color = (90, 90, 90)
            text_color = (220, 220, 220)
        pygame.draw.rect(screen, color, button_rs)
        pygame.draw.rect(screen, WHITE, button_rs, 2)
        label3 = FONT.render("Restart", True, text_color)
        width3, height3 = label3.get_size()
        screen.blit(label3, (button_rs.x + (button_rs.w - width3)//2,button_rs.y + (button_rs.h - height3)//2))


    def handle_event(self, event): #handles interaction with menus
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE: #close menu if escape
            self.close()
            return True
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: #if left click on menu open menu depending on which button mouse is on
            pos = pygame.mouse.get_pos()
            if self.get_pause_restart_button_rect().collidepoint(pos):
                self.manager.open_restart_menu()
                return True
            elif self.get_pause_levelselect_button_rect().collidepoint(pos):
                self.manager.open_level_select_menu()
                return True
            elif self.get_pause_controls_button_rect().collidepoint(pos):
                self.manager.open_help_menu()
                return True
        return False

class HelpMenu(PauseMenu):
    def draw(self, screen):
        overlay = self.Dim(180)
        screen.blit(overlay, (0, 0))

        screenwidth, screenheight = self.Screen_size()
        panel_w, panel_h = 520, 340
        panel = pygame.Rect((screenwidth - panel_w)//2, (screenheight - panel_h)//2, panel_w, panel_h)

        pygame.draw.rect(screen, (30, 30, 30), panel)
        pygame.draw.rect(screen, WHITE, panel, 2)

        lines = ["Controls","","W: Jump / Double Jump","A / D: Move Left / Right","S: Fast-fall while airborne","K: Primary Attack (repel/boost)","L: Grapple to nearest enemy","","ESC or Left Click: Close",]
        y = panel.y + 24 #starting y for text

        index = 0
        for text in lines:
            if index == 0:
                color = YELLOW
            else:
                color = WHITE
            textf = FONT.render(text, True, color)
            screen.blit(textf, (panel.x + 24, y))
            y += 36
            index += 1

    def handle_event(self, event):
        if (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE) or (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
            self.close()
            self.manager.open_pause_menu()

class LevelSelectMenu(PauseMenu):
    def get_level_select_panel_rect(self):
        screenwidth, screenheight = self.Screen_size()
        panel_w, panel_h = 560, 420
        return pygame.Rect((screenwidth - panel_w)//2, (screenheight - panel_h)//2, panel_w, panel_h)

    def level_select_boxes(self):
        panel = self.get_level_select_panel_rect()
        collumns = 3 #number columns in a row
        padding = 16  #spacing between each panel
        box_w = (panel.w - padding*(collumns+1)) // collumns
        box_h = 70
        indices = sorted(self.manager.unlocked_levels) #sorts already unlocked levels in order
        rects = []
        i = 0
        for index in indices:  # keep your variable name semantics
            rowcurrent = i // collumns #find which row the panel is on
            collumncurrent = i % collumns  #find which collumn the panel is in
            x = panel.x + padding + collumncurrent*(box_w + padding)
            y = panel.y + 70 + rowcurrent*(box_h + padding)
            rects.append((index, pygame.Rect(x, y, box_w, box_h)))  # return (level index, rect)
            i += 1
        return rects

    def draw(self, screen):
        overlay = self.Dim(200)
        screen.blit(overlay, (0, 0))
        panel = self.get_level_select_panel_rect()
        pygame.draw.rect(screen, (40, 40, 40), panel) #main panel
        pygame.draw.rect(screen, WHITE, panel, 2)
        title = FONT.render("Level Select", True, WHITE)
        screen.blit(title, (panel.x + 24, panel.y + 18))
        mousex, mousey = pygame.mouse.get_pos()
        boxes = self.level_select_boxes()

        for box in boxes: #e.g.box = (2, <Rect(300, 200, 150, 70)) 0=level number 1=rect
            levelnumb = box[0]
            rect = box[1]
            hovered = rect.collidepoint(mousex, mousey)

            if hovered:
                color = (100, 100, 100)
            else:
                color = (70, 70, 70)

            pygame.draw.rect(screen, color, rect) #level button
            pygame.draw.rect(screen, WHITE, rect, 2)
            label = FONT.render(str(levelnumb + 1), True, WHITE)
            labelwidth, lableheight = label.get_size()
            screen.blit(label, (rect.x + (rect.w - labelwidth)//2, rect.y + (rect.h - lableheight)//2))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.close()
            self.manager.open_pause_menu()
            return True
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = pygame.mouse.get_pos()
            for index, rect in self.level_select_boxes():
                if rect.collidepoint(mx, my):
                    self.manager.switch_level(index)
                    self.close()

class RestartMenu(PauseMenu):  # inherits open/close + helpers
    def Panel(self):
        screenwidth, screenheight = self.Screen_size()
        panelwidth, panelheight = 420, 220
        return pygame.Rect((screenwidth - panelwidth)//2, (screenheight - panelheight)//2, panelwidth, panelheight)

    def Buttons(self):
        panel = self.Panel()
        button_w, button_h = 140, 46
        gap = 24
        y = panel.y + panel.h - button_h - 24
        x1 = panel.x + (panel.w - (button_w*2 + gap))//2
        x2 = x1 + button_w + gap
        return pygame.Rect(x1, y, button_w, button_h), pygame.Rect(x2, y, button_w, button_h)  # Yes, No

    def draw(self, screen):
        overlay = self.Dim(180)
        screen.blit(overlay,(0,0))

        panel = self.Panel()
        pygame.draw.rect(screen,(50,50,50),panel) #restart panel
        pygame.draw.rect(screen,WHITE,panel,2)

        title = FONT.render("Restart level?", True, WHITE)
        screen.blit(title,(panel.x+24, panel.y+24))

        button_yes, button_no = self.Buttons()
        mousex, mousey = pygame.mouse.get_pos()

        if button_yes.collidepoint(mousex, mousey): #if hovered on yes
            color = (110, 110, 110)
            text_color = WHITE
        else:
            color = (90, 90, 90)
            text_color = (220, 220, 220)
        pygame.draw.rect(screen, color, button_yes)
        pygame.draw.rect(screen, WHITE, button_yes, 2)
        Yestext = FONT.render("Yes", True, text_color)
        width, height = Yestext.get_size()
        screen.blit(Yestext, (button_yes.x + (button_yes.w - width)//2, button_yes.y + (button_yes.h - height)//2))

        if button_no.collidepoint(mousex, mousey): #if hovered on no
            color = (110, 110, 110)
            text_color = WHITE
        else:
            color = (90, 90, 90)
            text_color = (220, 220, 220)
        pygame.draw.rect(screen, color, button_no)
        pygame.draw.rect(screen, WHITE, button_no, 2)
        Notext = FONT.render("No", True, text_color)
        wn, hn = Notext.get_size()
        screen.blit(Notext, (button_no.x + (button_no.w - wn)//2, button_no.y + (button_no.h - hn)//2))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.close()
            self.manager.open_pause_menu()
            return True
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = pygame.mouse.get_pos()
            button_yes, button_no = self.Buttons()
            if button_yes.collidepoint(mx, my):
                self.manager.respawn_player()
                self.close()
                return True
            if button_no.collidepoint(mx, my):
                self.close()
                self.manager.open_pause_menu()
                return True
        return False

class MenuManager:
    def __init__(self, respawn, level_switch, get_unlocked_levels):
        self.pause_menu = PauseMenu(self)
        self.help_menu = HelpMenu(self)
        self.level_select_menu = LevelSelectMenu(self)
        self.restart_menu = RestartMenu(self)
        self.active_menu = None

        self.respawn = respawn
        self.level_switch = level_switch
        self.get_unlocked_levels = get_unlocked_levels
        self.unlocked_levels = self.get_unlocked_levels()

    def open_pause_menu(self):
        self.active_menu = self.pause_menu
        self.pause_menu.open()

    def open_help_menu(self):
        self.active_menu = self.help_menu
        self.help_menu.open()

    def open_level_select_menu(self):
        self.active_menu = self.level_select_menu
        self.level_select_menu.open()

    def open_restart_menu(self):
        self.active_menu = self.restart_menu
        self.restart_menu.open()

    def is_any_menu_open(self):
        if self.active_menu is None:
            return False
        else:
            return self.active_menu.is_open

    def handle_event(self, event):
        if not self.is_any_menu_open(): #if no menu is open
            return False
        handled = self.active_menu.handle_event(event) #passes current input to whatever menu is active
        if not self.active_menu.is_open:
            self.active_menu = None
        return handled

    def draw(self, screen):
        if self.is_any_menu_open():
            self.active_menu.draw(screen)

    def respawn_player(self):
        self.respawn()

    def switch_level(self, index):
        self.level_switch(index)
        self.unlocked_levels = self.get_unlocked_levels()

class Timer:
    def __init__(self):
        self.frames = 0          #Current Level
        self.total_frames = 0    #Whole timer game active

    def update(self):
        self.frames += 1
        self.total_frames += 1

    def reset(self):
        self.frames = 0

    def get_level_seconds(self):
        return self.frames // 60

    def get_total_seconds(self):
        return self.total_frames // 60

    def get_time(self):
        total_seconds = self.frames // 60
        minutes = total_seconds // 60
        seconds = total_seconds % 60

        if minutes < 10:
            min_str = "0" + str(minutes)
        else:
            min_str = str(minutes)

        if seconds < 10:
            sec_str = "0" + str(seconds)
        else:
            sec_str = str(seconds)
        return min_str + ":" + sec_str


class DeathCounter:
    def __init__(self):
        self.deaths = 0

    def add(self):
        self.deaths += 1

    def reset(self):
        self.deaths = 0

    def get(self):
        return self.deaths

def reset_damage_modifier():
    death_counter.reset()
    timer.total_frames = 0

#Constants
health_bar = Healthbar(30, 25, 300, 10)
grapple_bar = Grapple_Charge_Bar(30, 45, 300, 10)
death_counter = DeathCounter()
screen_size_x = 700
screen_size_y = 500
size = (screen_size_x, screen_size_y)
screen = pygame.display.set_mode(size, pygame.RESIZABLE)
pygame.display.set_caption("My Game")

done = False
clock = pygame.time.Clock()


Level_list = []
for level_name in LEVELS:
    Level_list.append(level_name) #add all levels/keys of levels into list
current_level = 0
platforms, player, enemies, goals = load_level(Level_list[current_level]) 
unlocked_levels = [0]

camera  = Camera(player)
follow = Follow(camera, player)
border = Border(camera, player)
auto = Auto(camera, player)
camera.setmethod(follow)
crossed = False

PATH_NODES, PATH_GRAPH = Reachability_Graph(platforms)
#WORLDEDITOR
EDITOR_ENABLED = False
editor_selected = None  #currently selected platform
editor_drag_offset = (0, 0)  #distance of mouse to topleft of platform (keeps mouse on the part you clicked on platform instead of snapping topleft)
editor_mode = "move"
selected_edge = None #store which edge you are going to stretch
clickleniency = 5     #How close the mouse must be to an edge too select the edge
Minimum_Plat_Width = 20 #minimum width so not 0/negative
Minimum_Plat_Height = 20
editor_enemy_selected = None
enemy_drag_offset = (0, 0)

manager = MenuManager(Respawn, Switch_level, Unlocked_levels)
timer = Timer()
while not done:
    timer.update()
    grapple_bar.update(player.hor_velocity, player.vert_velocity)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if manager.is_any_menu_open():# Route to menu manager first if any menu is open
            if manager.handle_event(event):
                continue
        if event.type == pygame.KEYDOWN and event.key == pygame.K_v:  #Editor toggle
            EDITOR_ENABLED = not EDITOR_ENABLED
            editor_selected = None
            editor_enemy_selected = None
        if EDITOR_ENABLED and event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:  #cancel selection (Esc)
            editor_selected = None
            editor_enemy_selected = None
        if not EDITOR_ENABLED and event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            manager.open_pause_menu()
            continue

        if EDITOR_ENABLED and event.type == pygame.KEYDOWN and event.key == pygame.K_b:  #add platform at mouse position
            world_x_coord, world_y_coord = world_mouse(camera)
            width = 200
            height = 200
            p = create_platform_at(Level_list[current_level], world_x_coord - width//2, world_y_coord - height//2, width, height)
            editor_selected = p #currentplat selected
            editor_drag_offset = (world_x_coord - p.platformleftx, world_y_coord - p.platformtop)

        if EDITOR_ENABLED and event.type == pygame.KEYDOWN and event.key == pygame.K_m: 
            centrex, centrey = world_center(camera)
            width = 200
            height = 200
            p = create_platform_at(Level_list[current_level], centrex - width//2, centrey - height//2, width, height) #create platform at centre of screen
            editor_selected = p
            editor_mode = "move" #change to movemode after inserting
            editor_drag_offset = (centrex - p.platformleftx, centrey - p.platformtop)

        if EDITOR_ENABLED and event.type == pygame.KEYDOWN and event.key == pygame.K_c: #create new enemy
            centrex, centrey = world_center(camera)
            e = create_enemy_at(Level_list[current_level], centrex, centrey, "melee")
            editor_enemy_selected = e
            enemy_drag_offset = (centrex - e.playerx, centrey - e.playery)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_x:
                reset_damage_modifier()

        if EDITOR_ENABLED and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            world_x_coord, world_y_coord = world_mouse(camera)
            editor_selected = None #refresh variables
            editor_mode = "move"
            selected_edge = None
            for p in platforms:
                edge = Select_Edge(p, world_x_coord, world_y_coord) #check if near edge
                if edge:
                    editor_selected = p
                    editor_mode = "resize"
                    selected_edge = edge
                    break
            if editor_selected is None: #if not near edge drag
                for p in platforms:
                    if p.Hitbox_Rect.collidepoint(world_x_coord, world_y_coord):
                        editor_selected = p
                        editor_mode = "move"
                        editor_drag_offset = (world_x_coord - p.platformleftx, world_y_coord - p.platformtop)
                        break
            if editor_selected is None: #if didnt click a platform
                for e in enemies:
                    if e.Player_Rect.collidepoint(world_x_coord, world_y_coord): #if mouse in enemy hitbox drag
                        editor_enemy_selected = e
                        enemy_drag_offset = (world_x_coord - e.playerx, world_y_coord - e.playery)
                        break

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                camera.setmethod(follow)
            elif event.key == pygame.K_2:
                camera.setmethod(auto)
            elif event.key == pygame.K_3:
                camera.setmethod(border)
            elif event.key == pygame.K_n:  #SHORTCUT TO SWITCH TO NEXT LEVEL DELETE LATER
                current_level = (current_level + 1) % len(Level_list)
                if current_level not in unlocked_levels:
                    unlocked_levels.append(current_level)
                platforms, player, enemies, goals = load_level(Level_list[current_level])
                PATH_NODES, PATH_GRAPH = Reachability_Graph(platforms)
                camera = Camera(player)
                follow = Follow(camera, player)
                camera.setmethod(follow)

        if EDITOR_ENABLED and event.type == pygame.MOUSEBUTTONUP and event.button == 1: #when mouse released save
            if editor_selected is not None:
                sync_platform_to_level(Level_list[current_level], editor_selected)
                save_sys.save_data(LEVELS, "levels")
                # REBUILD NAVGRAPH AFTER EDIT
                PATH_NODES, PATH_GRAPH = Reachability_Graph(platforms)
            if editor_enemy_selected is not None:
                sync_enemy_to_level(Level_list[current_level], editor_enemy_selected)
                save_sys.save_data(LEVELS, "levels")

    if not manager.is_any_menu_open(): #if not open continue with world logic
        if EDITOR_ENABLED:
            if editor_selected is not None and pygame.mouse.get_pressed()[0]:
                mousex, mousey = world_mouse(camera)
                p = editor_selected
                if editor_mode == "move":
                    new_x = int(mousex - editor_drag_offset[0]) #compute topleft
                    new_y = int(mousey - editor_drag_offset[1])
                    p.update_platform(new_x, new_y, p.platformwidth, p.platformheight) #updates sprite/mask/hitbox
                elif editor_mode == "resize" and selected_edge:
                    x0 = p.platformleftx
                    y0 = p.platformtop
                    w0 = p.platformwidth
                    h0 = p.platformheight
                    right = x0 + w0
                    bottom = y0 + h0
                    if selected_edge == "left":
                        new_left = min(mousex, right - Minimum_Plat_Width) #find the leftest edge
                        new_width = right - new_left
                        p.update_platform(int(new_left), y0, int(new_width), h0)
                    elif selected_edge == "right":
                        new_right = max(mousex, x0 + Minimum_Plat_Width)
                        new_width = new_right - x0
                        p.update_platform(x0, y0, int(new_width), h0)
                    elif selected_edge == "top":
                        new_top = min(mousey, bottom - Minimum_Plat_Height)
                        new_height = bottom - new_top
                        p.update_platform(x0, int(new_top), w0, int(new_height))
                    elif selected_edge == "bottom":
                        new_bottom = max(mousey, y0 + Minimum_Plat_Height)
                        new_height = new_bottom - y0
                        p.update_platform(x0, y0, w0, int(new_height))

            if editor_enemy_selected is not None and pygame.mouse.get_pressed()[0]:
                mousex, mousey = world_mouse(camera)
                e = editor_enemy_selected
                new_x = int(mousex - enemy_drag_offset[0])
                new_y = int(mousey - enemy_drag_offset[1])
                e.playerx = new_x
                e.playery = new_y
                e.Player_Rect.topleft = e.Sprite_rect_pos()
        else:
            previous_top = player.playery
            for x in enemies:  
                x.Roam(player)  
                if x.is_ranged:
                    x.Laser_State_Update(player)

            keys = pygame.key.get_pressed()
            player.movement(keys)
            player.grapple_input(keys, enemies)   
            player.grapple_update()      

            player.playerx += player.hor_velocity
            player.Player_Rect.topleft = player.Sprite_rect_pos()
            for p in platforms:
                player.Platform_Collision_H(p)
            player.Player_Rect.topleft = player.Sprite_rect_pos()
            player.playery += player.vert_velocity
            player.Player_Rect.topleft = player.Sprite_rect_pos() 
            for p in platforms:
                player.Platform_Collision_V(p, previous_top)

            landed = False
            player.curr_plat = None   #reset each frame
            feet_y = player.playery + player.SpriteHeight
            for p in platforms:
                box = p.Hitbox_Rect
                horizontally_over = player.playerx + player.SpriteWidth > box.left and player.playerx < box.right
                if horizontally_over and abs(feet_y - box.top) <= 1:
                    landed = True
                    player.curr_plat = p   #remember which platform
                    break

            player.touch_ground = landed
            if landed:
                player.vert_velocity = 0


            for x in goals:
                if player.Player_Rect.colliderect(x):
                    timer.reset()  #Reset timer every time move on to next level
                    current_level = (current_level + 1)
                    if current_level >= len(Level_list):
                        current_level = len(Level_list) - 1
                    if current_level not in unlocked_levels:
                        unlocked_levels.append(current_level)
                    platforms, player, enemies, goals = load_level(Level_list[current_level])
                    camera = Camera(player)
                    follow = Follow(camera, player)
                    camera.setmethod(follow)
                    break
            # attacks
            player.Primary_attack(keys)
            player.Primarycooldown()
            
            hit_something = False

            for p in platforms:
                # Ignore the platform the player is standing on for horizontal attacks
                if (player.attack_direction == "left" or player.attack_direction == "right") and p == player.curr_plat:
                    continue #dont check for this iteration of loop
                if player.Attack_Collision_Platform(p):
                    hit_something = True
                    break

            #PLAYER DAMAGE
            if hit_something == False:
                for x in enemies:
                    if x in player.Alreadyhit_enemies:
                        continue
                    if player.Attack_Collision_Enemy(x):
                        hit_something = True  
                        x.health -= player.Primary_damage
                        player.Alreadyhit_enemies.append(x)
                        if x.health <= 0:                 
                            if player.grapple_target is x:     
                                player.cancel_grapple()           
                            enemies.remove(x)
                        break

            if hit_something: 
                player.attack_cooldown = player.attack_frame  #rewards player by resetting cooldown
                if player.attack_direction == "right":
                    player.hor_velocity = -player.knockback_speed
                    player.knockback_frames = 10 #horizontal speed on ground is instantly correct unlike air where its gradual need to use knockback frames to negate player input
                elif player.attack_direction == "left":
                    player.hor_velocity = player.knockback_speed
                    player.knockback_frames = 10
                elif player.attack_direction == "down":
                    player.vert_velocity = -12
                    player.touch_ground = False
                elif player.attack_direction == "up":
                    player.vert_velocity = 12
                    player.touch_ground = False
            
            #EXPLOSION DAMAGE
            if player.explosion_playing and player.explosion_mask is not None:
                for e in enemies[:]:
                    if e in player.explosion_Alreadyhit_enemies:
                        continue
                    offset = e.Player_Rect.x - player.explosion_rect.x, e.Player_Rect.y - player.explosion_rect.y
                    if player.explosion_mask.overlap(e.Player_Mask, offset):
                        e.health -= player.explosion_damage
                        player.explosion_Alreadyhit_enemies.append(e)
                        if e.health <= 0:
                            if player.grapple_target is e:
                                player.cancel_grapple()
                            enemies.remove(e)

            for x in enemies:
                if not x.occupied: #dont check enemies not currently attacking
                    continue
                if x.attack_direction == "right":
                    atk_rect = x.Enemy_Attack_Right_Rect
                    atk_mask = x.Enemy_Attack_Right_Mask
                elif x.attack_direction == "left":
                    atk_rect = x.Enemy_Attack_Left_Rect
                    atk_mask = x.Enemy_Attack_Left_Mask
                elif x.attack_direction == "down":
                    atk_rect = x.Enemy_Attack_Down_Rect
                    atk_mask = x.Enemy_Attack_Down_Mask
                elif x.attack_direction == "up":
                    atk_rect = x.Enemy_Attack_Up_Rect
                    atk_mask = x.Enemy_Attack_Up_Mask

                offset = (player.Player_Rect.x - atk_rect.x, player.Player_Rect.y - atk_rect.y) #how far player from enemy attack
                if atk_mask.overlap(player.Player_Mask, offset):
                    dmg = int(x.Primary_damage * player.damage_modifier())
                    player.take_damage(dmg, x.attack_direction)
                    break

            if landed:                               
                player.extra_jumps = player.max_extra_jumps
            
            if player.health <= 0:
                death_counter.add()              # <<< count a death
                player.playerx = player.spawn_x  #respawn point
                player.playery = player.spawn_y
                player.Player_Rect.topleft = player.Sprite_rect_pos()
                player.hor_velocity = 0
                player.vert_velocity = 0
                player.health = player.player_maxhp
                player.hurt_cooldown = player.hurt_cooldown_max  #spawn protection
                player.cancel_grapple()

    camera.refresh_center()
    camera.scroll()
    screen.fill(BLACK)
    for p in platforms:
        p.draw(screen, camera.offset, platforms)

    time_text = FONT.render(timer.get_time(), True, WHITE)
    screen_width, screen_height = pygame.display.get_surface().get_size()
    x = screen_width - time_text.get_width() - 20
    y = 20
    screen.blit(time_text, (x, y))

    for g in goals:
        pygame.draw.rect(screen, WHITE, pygame.Rect(g.x - camera.offset.x, g.y - camera.offset.y, g.w, g.h))
    
    if Level_list[current_level] == "Level1":
        prompt1 = FONT.render("Use W A S D to move -->", True, WHITE)
        screen.blit(prompt1, (120 - camera.offset.x, 700 - camera.offset.y))
        prompt2 = FONT.render("Enter Portal to Move on", True, WHITE)
        screen.blit(prompt2, (2000 - camera.offset.x, 700 - camera.offset.y))
    
    if Level_list[current_level] == "Level2":
        prompt1 = FONT.render("Press W again while in the air to double jump", True, WHITE)
        screen.blit(prompt1, (-260 - camera.offset.x, 350 - camera.offset.y))
        if player.playerx >= 300:
            prompt2 = FONT.render("Strike the ground using K to repel yourself even higher", True, WHITE)
            screen.blit(prompt2, (300 - camera.offset.x, 150 - camera.offset.y))

        if player.playerx >= 1000:
            prompt2 = FONT.render("Same repulsion can be done horizontally", True, WHITE)
            screen.blit(prompt2, (1000 - camera.offset.x, 0 - camera.offset.y))

        if player.playerx >= 1300:
            crossed = True
        if crossed:
            prompt2 = FONT.render("Momentum from repulsion can be conserved to reach further", True, WHITE)
            screen.blit(prompt2, (1200 - camera.offset.x, 220 - camera.offset.y))

    player.draw(screen, camera.offset)
    for x in enemies:
        x.draw(screen, camera.offset) 
    health_bar.draw(screen, player.health, player.player_maxhp)
    grapple_bar.draw(screen)

    #EDITOR OVERLAY
    if EDITOR_ENABLED:
        for p in platforms:
            r = pygame.Rect(p.Hitbox_Rect.x - camera.offset.x, p.Hitbox_Rect.y - camera.offset.y, p.Hitbox_Rect.w, p.Hitbox_Rect.h) #initial coords
            pygame.draw.rect(screen, YELLOW, r, 1) #Yellow line around each platform
        if editor_selected is not None:
            p = editor_selected
            r = pygame.Rect(p.Hitbox_Rect.x - camera.offset.x, p.Hitbox_Rect.y - camera.offset.y, p.Hitbox_Rect.w, p.Hitbox_Rect.h)
            pygame.draw.rect(screen, BLUE, r, 2) #Blue on selected platform
            screen.blit(FONT.render(p.level_key, True, WHITE), (r.x, r.y - 20)) #White text displaying platform name

    manager.draw(screen)    # Draw active menu

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
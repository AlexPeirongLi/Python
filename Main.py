import pygame
import math
from abc import ABC, abstractmethod

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 255, 255)

Gravity = 0.6
Terminal_velocity = 12
Jump_velocity = -10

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
            "e1": {"x": 300, "y": 200},
            "e2": {"x": 400, "y": 200},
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
        e = current_level["enemies"][key]
        new_enemy = Melee_Enemy(e["x"], e["y"], platforms)
        enemies.append(new_enemy)
    for e in enemies:
        e.Player_Rect.topleft = e.Sprite_rect_pos()

    goals = []
    for key in current_level["goals"]:
        g = current_level["goals"][key]
        goals.append(pygame.Rect(g["x"], g["y"], g["w"], g["h"]))
    return platforms, player, enemies, goals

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
        self.platformbottom = platformtop + platformheight  #don't want to teleport player above platform when walking under it
        self.platformrightx = platformleftx + platformwidth
        #Platform
        self.Platform_Sprite = pygame.image.load("Platform.png").convert_alpha()
        self.Platform_Sprite = pygame.transform.scale(self.Platform_Sprite, (self.platformwidth, self.platformheight))
        self.Platform_Mask = pygame.mask.from_surface(self.Platform_Sprite)
        self.Drawn_Platform_Rect = self.Platform_Sprite.get_rect(topleft=(platformleftx, platformtop)) #Sets intial positon of platform
        #Border
        self.borderwidth = 10
        self.borderheight = self.platformheight
        self.left_edge_rect = None
        self.right_edge_rect = None
        Collision_Sprite_Platform = self.Platform_Mask.get_bounding_rects()
        if Collision_Sprite_Platform:
            Collision_Sprite_Platform = Collision_Sprite_Platform[0] #in case nothing in list dont check 
        else:
            Collision_Sprite_Platform = pygame.Rect(0, 0, self.platformwidth, self.platformheight)
        self.Hitbox_Rect = pygame.Rect(
            self.Drawn_Platform_Rect.x + Collision_Sprite_Platform.x, #x coordinates where platoform wants to be drawn + offset
            self.Drawn_Platform_Rect.y + Collision_Sprite_Platform.y, #offset = (how far inside the sprite the first visible pixel is)
            Collision_Sprite_Platform.w,
            Collision_Sprite_Platform.h
        )

    def _border_stop_y(self, x, w, platforms): #How tall border should be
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
        left_stop = self._border_stop_y(left_x, self.borderwidth, platforms) #how far down the bar should extend
        left_h = max(0, border_top - left_stop) #height of bar
        if left_h > 0:
            self.left_edge_rect = pygame.Rect(left_x, border_top - left_h, self.borderwidth, left_h) #if bar height not 0 draw bar
            #pygame.draw.rect(screen, YELLOW,pygame.Rect(self.left_edge_rect.x - offset.x, self.left_edge_rect.y - offset.y, self.left_edge_rect.w, self.left_edge_rect.h)) #COMMENTED OUT 
        else:
            self.left_edge_rect = None

        #RIGHT BAR
        right_stop = self._border_stop_y(right_x, self.borderwidth, platforms)
        right_h = max(0, border_top - right_stop)

        if right_h > 0:
            self.right_edge_rect = pygame.Rect(right_x, border_top - right_h, self.borderwidth, right_h)
            #pygame.draw.rect(screen, YELLOW,pygame.Rect(self.right_edge_rect.x - offset.x, self.right_edge_rect.y - offset.y, self.right_edge_rect.w, self.right_edge_rect.h))
        else:
            self.right_edge_rect = None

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
        self.attack_duration = 10
        self.attack_direction = "right" #locks attack direction
        self.Primary_width = 100
        self.Primary_height = 30
        self.Primary_damage = 20
        self.knockback_frames = 0                 
        self.knockback_speed = 7.5 
        #GRAPPLER
        self.is_grappling = False         #Is grapple active                      
        self.grapple_extending = False    #Rope flying to enemy 
        self.grapple_pulling = False       #Rope attatched                  
        self.grapple_held = False         #Same logic as double jump only used when pressed once                      
        self.grapple_speed = 20            #Speed grapple shoots out          
        self.grapple_pull_speed = 10                             
        self.grapple_max_length = 300         #distance grapple can extend               
        self.grapple_start = vec(self.playerx, self.playery)       
        self.grapple_tip = vec(self.playerx, self.playery)     #end of rope position
        self.grapple_dir = vec(0, 0)            #direction of rope
        # Speed Scaling Grapple
        self.grapple_speed_scale = 0.10  
        self.grapple_max_mult   = 3.0     #multiplier cap
        self.grapple_speed_mult = 1.0     
        self.grapple_target = None  
        #PLAYER Character Sprite
        self.SpriteWidth = 50
        self.SpriteHeight = 50
        self.Player_Green_Sprite = pygame.image.load("Player_GREEN_Facing_Right.png").convert_alpha()
        self.Player_Green_Sprite = pygame.transform.scale(self.Player_Green_Sprite, (self.SpriteWidth, self.SpriteHeight))
        self.Player_Red_Sprite = pygame.image.load("Player_RED_Facing_Right.png").convert_alpha()
        self.Player_Red_Sprite = pygame.transform.scale(self.Player_Red_Sprite, (self.SpriteWidth, self.SpriteHeight))
        self.Player_Mask = pygame.mask.from_surface(self.Player_Green_Sprite)
        self.Player_Rect = self.Player_Green_Sprite.get_rect() #Rectangular dimensions of sprite
        self.Player_Color = self.Player_Green_Sprite
        #PLAYER Attack Sprite
        self.Player_Right_Attack = pygame.image.load("Attack_Right.png").convert_alpha()
        self.Player_Right_Attack = pygame.transform.scale(self.Player_Right_Attack, (self.Primary_width, self.Primary_height))
        self.Attack_Right_Mask = pygame.mask.from_surface(self.Player_Right_Attack)
        self.Attack_Right_Rect = self.Player_Right_Attack.get_rect()
        self.Player_Left_Attack = pygame.image.load("Attack_Left.png").convert_alpha()
        self.Player_Left_Attack = pygame.transform.scale(self.Player_Left_Attack, (self.Primary_width, self.Primary_height))
        self.Attack_Left_Mask = pygame.mask.from_surface(self.Player_Left_Attack)
        self.Attack_Left_Rect = self.Player_Left_Attack.get_rect()
        self.Player_Down_Attack = pygame.image.load("Attack_Down.png").convert_alpha()
        self.Player_Down_Attack = pygame.transform.scale(self.Player_Down_Attack, (self.Primary_height, self.Primary_width))
        self.Attack_Down_Mask = pygame.mask.from_surface(self.Player_Down_Attack)
        self.Attack_Down_Rect = self.Player_Down_Attack.get_rect()
        self.Player_Up_Attack = pygame.image.load("Attack_Up.png").convert_alpha()
        self.Player_Up_Attack = pygame.transform.scale(self.Player_Up_Attack, (self.Primary_height, self.Primary_width))
        self.Attack_Up_Mask = pygame.mask.from_surface(self.Player_Up_Attack)
        self.Attack_Up_Rect = self.Player_Up_Attack.get_rect()

    def Sprite_rect_pos(self):
        return self.playerx, self.playery

    def draw(self, screen, offset):
        screen.blit(self.Player_Color, (self.playerx - offset.x, self.playery - offset.y)) 
        if self.occupied:
            self.draw_Primary(screen, offset)
        if self.is_grappling:
            playercentre_x = int(self.playerx + self.SpriteWidth * 0.5 - offset.x)
            playercentre_y = int(self.playery + self.SpriteHeight * 0.5 - offset.y)
            grapplex  = int(self.grapple_tip.x - offset.x)
            grappley  = int(self.grapple_tip.y - offset.y)
            pygame.draw.line(screen, WHITE, (playercentre_x, playercentre_y), (grapplex, grappley), 2)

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
        if self.grapple_pulling:                      #If grapple has been attatched, player speed ignored so grapple constant speed    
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
        if keys[pygame.K_k] and self.occupied == False and self.attack_cooldown == 0:
            self.occupied = True
            self.attack_frame = self.attack_duration  
            self.attack_cooldown = 30
            self.attack_direction = self.aim_direction

    def Primarycooldown(self):
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1   #counts down cooldown
        if self.occupied:
            self.attack_frame -= 1  #counts down how long attack lingers
            if self.attack_frame == 0:
                self.occupied = False
        if self.hurt_cooldown > 0:
            self.hurt_cooldown -= 1

    def draw_Primary(self, screen, offset):
        if self.attack_direction == "right":
            attackcordx = self.playerx + self.SpriteWidth
            attackcordy = self.playery + (self.SpriteHeight // 4)
            screen.blit(self.Player_Right_Attack, (attackcordx - offset.x, attackcordy - offset.y))
            self.Attack_Right_Rect.x = attackcordx
            self.Attack_Right_Rect.y = attackcordy
        elif self.attack_direction == "left":
            attackcordx = self.playerx - self.Primary_width
            attackcordy = self.playery + (self.SpriteHeight // 4)
            screen.blit(self.Player_Left_Attack, (attackcordx - offset.x, attackcordy - offset.y))
            self.Attack_Left_Rect.x = attackcordx
            self.Attack_Left_Rect.y = attackcordy
        elif self.attack_direction == "down":
            attackcordx = self.playerx + self.SpriteWidth / 4 - 0.5
            attackcordy = self.playery + self.SpriteHeight
            screen.blit(self.Player_Down_Attack, (attackcordx - offset.x, attackcordy - offset.y))
            self.Attack_Down_Rect.x = attackcordx
            self.Attack_Down_Rect.y = attackcordy
        elif self.attack_direction == "up":
            attackcordx = self.playerx + 12
            attackcordy = self.playery - self.SpriteHeight * 2 - 2
            screen.blit(self.Player_Up_Attack, (attackcordx - offset.x, attackcordy - offset.y))
            self.Attack_Up_Rect.x = attackcordx
            self.Attack_Up_Rect.y = attackcordy            

    def Attack_Collision(self,plat):
        if self.occupied == False:  #currently attacking?
            return False
        if self.attack_direction == "right":
            atk_rect = self.Attack_Right_Rect
            atk_mask = self.Attack_Right_Mask
        elif self.attack_direction == "left":
            atk_rect = self.Attack_Left_Rect
            atk_mask = self.Attack_Left_Mask
        elif self.attack_direction == "down":
            atk_rect = self.Attack_Down_Rect
            atk_mask = self.Attack_Down_Mask
        elif self.attack_direction == "up":
            atk_rect = self.Attack_Up_Rect
            atk_mask = self.Attack_Up_Mask
        else:
            return False
        offset = (plat.Drawn_Platform_Rect.x - atk_rect.x, plat.Drawn_Platform_Rect.y - atk_rect.y)
        return bool(atk_mask.overlap(plat.Platform_Mask, offset))
    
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
        if self.occupied == False:
            return False
        if self.attack_direction == "right":
            atk_rect = self.Attack_Right_Rect
            atk_mask = self.Attack_Right_Mask
        elif self.attack_direction == "left":
            atk_rect = self.Attack_Left_Rect
            atk_mask = self.Attack_Left_Mask
        elif self.attack_direction == "down":
            atk_rect = self.Attack_Down_Rect
            atk_mask = self.Attack_Down_Mask
        elif self.attack_direction == "up":
            atk_rect = self.Attack_Up_Rect
            atk_mask = self.Attack_Up_Mask
        else:
            return False
        offset = (enemy.Player_Rect.x - atk_rect.x, enemy.Player_Rect.y - atk_rect.y)
        return bool(atk_mask.overlap(enemy.Player_Mask, offset))
        
    def grapple_input(self, keys, enemies):
        if keys[pygame.K_l] and not self.grapple_held and not self.is_grappling: #if L was already held and then pressed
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
            if d.length() > 0: #if there is distance between player and enemy
                self.grapple_dir = d.normalize() #direction of rope (ratio of x and y) prevenets this value from interfering in the speed of the grapple in (self.grapple_tip += self.grapple_dir * self.grapple_speed)
            else:                                  #only want grapple speed to modify the speed of grapple
                self.grapple_dir.x = 0  #if enemy and player on the same spot dont aim anywhere so grapple doesnt shoot as 0 multiplied by a number = 0
                self.grapple_dir.y = 0
            self.grapple_speed_mult = min(self.grapple_max_mult, 1.0 + self.grapple_speed_scale * ((self.hor_velocity**2 + self.vert_velocity**2) ** 0.5)) #grapple speed multiplied my speed of player (more smooth)
            self.is_grappling = True
            self.grapple_extending = True
            self.grapple_pulling = False
            
        self.grapple_held = keys[pygame.K_l] #updates to be currently being held

    def grapple_update(self):  
        if self.is_grappling == False or self.grapple_target == None: 
            return           
        enemycentre_x = self.grapple_target.playerx + self.grapple_target.SpriteWidth * 0.5
        enemycentre_y = self.grapple_target.playery + self.grapple_target.SpriteHeight * 0.5

        if self.grapple_extending:                   
            self.grapple_tip += self.grapple_dir * self.grapple_speed #extend graple
            if (self.grapple_tip - self.grapple_start).length_squared() > (self.grapple_max_length * self.grapple_max_length):
                self.cancel_grapple() #stop grapple extending if above grapple limit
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

    def cancel_grapple(self):                            
        self.is_grappling = False
        self.grapple_extending = False
        self.grapple_pulling = False
        self.grapple_target = None

        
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
        #Enemy Spirte
        self.SpriteWidth = 50
        self.SpriteHeight = 50
        self.Enemy_Sprite = pygame.image.load("Enemy.png").convert_alpha()
        self.Enemy_Sprite = pygame.transform.scale(self.Enemy_Sprite, (self.SpriteWidth, self.SpriteHeight))
        self.Player_Color = self.Enemy_Sprite
        self.Player_Mask = pygame.mask.from_surface(self.Enemy_Sprite)
        self.Player_Rect = self.Enemy_Sprite.get_rect()
        #Aggro
        self.patrol_speed = 1
        self.direction = 1  # 1 = right, -1 = left
        self.aggro_radius = 150  #Enemy detection radius
        self.chase_speed  = 3
        self.show_aggro   = True
        #Attack
        self.occupied = False
        self.attack_cooldown = 0
        self.attack_duration = 10
        self.attack_direction = "right"
        self.Primary_width = 100
        self.Primary_height = 30
        self.Primary_damage = 10

        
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

        self.jump_speed = Jump_velocity      #vert jump speed
        self.jump_hspeed = self.chase_speed  #hor jump speed
        self.max_jump_sim_frames = 90         #number of frames jump test can last otherwise infinite jump state   

        self.returning_to_center = False
        self.return_target_x = 0.0
        self.center_tolerance = 6.0
        self.stuck_frames = 0         # Counts consecutive frames which enemy does not move so stuck
        self.stuck_frame_limit = 18     # number of frames for enemy to realise it is stuck
        self._last_x_for_stuck = float(x)      # previous x

    def _start_return_to_center(self, cur_plat):
        self.returning_to_center = True
        self.return_target_x = cur_plat.Hitbox_Rect.centerx    #enemy tries to return to centre of platform
        self.stuck_frames = 0
        self._last_x_for_stuck = self.playerx

    def _try_gap_jump(self, direction, cur_plat): #if moving left check if player can jump off left edge and land on platform and vice versa
        if self.touch_ground == False:
            return False
        if direction < 0:  #direction -1 = left 1 = right if jumping left use left edge of enemy 
            start_x = self.playerx
        else:
            start_x = self.playerx + self.SpriteWidth - 1
        start_y = cur_plat.Hitbox_Rect.top - self.SpriteHeight                #aligns player and platform feet right on platform top
        landing = self._simulate_jump_path(start_x, start_y, direction)
        if landing is None:
            return False  #no possible jumps dont jump
        self.vert_velocity = self.jump_speed #jump
        self.hor_velocity  = direction * self.jump_hspeed 
        self.touch_ground  = False 
        return True

    def _simulate_jump_path(self, startingx, startingy, direction):
        hor_vel = direction * self.jump_hspeed
        vert_vel = self.jump_speed
        x = float(startingx)
        y = float(startingy)
        prev_bottom = y + self.SpriteHeight

        for _ in range(self.max_jump_sim_frames):  #simulates jump for certain frames 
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
                if vert_vel > 0 and prev_bottom <= top <= cur_bottom: #if simulated player falling and overlap with platform verticaly
                    if test_rect.right > p.Hitbox_Rect.left and test_rect.left < p.Hitbox_Rect.right: #if overlap horizontally with platform
                        return p.Hitbox_Rect
            prev_bottom = cur_bottom 
        return None

    def Attack_decide(self, player): 
        if self.attack_cooldown > 0 or self.occupied:  #If not occupied
            return 

        # centers                                                  
        enemycentre_x = self.playerx + self.SpriteWidth  * 0.5                   
        enemycentre_y = self.playery + self.SpriteHeight * 0.5                
        playercentre_x = player.playerx + player.SpriteWidth  * 0.5             
        playercentre_y = player.playery + player.SpriteHeight * 0.5             
        #Aggro radius
        dx = playercentre_x - enemycentre_x                                                
        dy = playercentre_y - enemycentre_y
        if (dx*dx + dy*dy) > (self.aggro_radius * self.aggro_radius): #if player outside detection radius dont attack
            return                                                  
        
        horizontal_leniencyforvert = abs(dx) <= 20                            
        if playercentre_y < enemycentre_y and horizontal_leniencyforvert:  #if player above enemy and close enough   
            self.attack_direction = "up"                        
        elif playercentre_y > enemycentre_y and horizontal_leniencyforvert: #if player below enemy and close enough                            
            self.attack_direction = "down"                         
        else:                                                      
            self.attack_direction = "right" if dx > 0 else "left"      
        #Attack done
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
        if self.occupied == False:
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

    def _standing_on_platform(self): #checks if currently standing on platform
        feet_y = self.playery + self.SpriteHeight
        for p in self.platforms:
            box = p.Hitbox_Rect #collision box
            if (self.playerx + self.SpriteWidth > box.left and self.playerx < box.right and abs(feet_y - box.top) <= 1): #if horizontally overlpaping and standing on surface (1 pixel tolerance)
                return p #retursn which platform currently being stood on
        return None

    def Roam(self,player):
        enemycentre_x = self.playerx + self.SpriteWidth  * 0.5  
        enemycentre_y = self.playery + self.SpriteHeight * 0.5  
        playercentre_x = player.playerx + player.SpriteWidth  * 0.5  
        playercentre_y = player.playery + player.SpriteHeight * 0.5

        dx = playercentre_x - enemycentre_x   #difference in x
        dy = playercentre_y - enemycentre_y   #difference in y
        in_aggro = (dx*dx + dy*dy) <= (self.aggro_radius * self.aggro_radius)
        self.Attack_decide(player)

        cur_plat = self._standing_on_platform() 

        #RETURN TO CENTRE ONCE CANT JUMP TO NEXT PLATFORM
        if self.returning_to_center and cur_plat is not None:
            center_x = float(self.return_target_x) #centre plat

            if (self.playerx + self.SpriteWidth * 0.5) < center_x: #change direction depending if center is left or right of enemy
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
                self.returning_to_center = False #successfully returned to center
                self.stuck_frames = 0

            if abs(self.playerx - self._last_x_for_stuck) < 0.1:             #if x barely changes across frames enemy stuck
                self.stuck_frames += 1 
                if self.stuck_frames >= self.stuck_frame_limit:
                    self.returning_to_center = False #stop trying to return to center
                    self.stuck_frames = 0
            else: #once moving again reset stuck frames so doesnt build up over time over things such as staircases
                self.stuck_frames = 0 
                self._last_x_for_stuck = self.playerx

            if self.touch_ground == False:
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

        #AGGRO
        if in_aggro:  #Face and move toward player's x 
            self.direction = 1 if playercentre_x > enemycentre_x else -1 
            self.hor_velocity = self.chase_speed * self.direction   
        else: 
            #Normal patrol 
            self.direction_facing = "right" if self.direction > 0 else "left"   #Only in patrol mode
            self.hor_velocity = self.patrol_speed * self.direction

        # move horizontally, resolve walls
        self.playerx += self.hor_velocity
        self.Player_Rect.topleft = self.Sprite_rect_pos()
        hit_wall = False
        for p in self.platforms:
            if self.Platform_Collision_H(p):
                hit_wall = True
        if hit_wall:
            self.direction *= -1 #changes hor direction if collided

        if cur_plat is not None:
            if self.direction > 0 and cur_plat.right_edge_rect and self.Player_Rect.colliderect(cur_plat.right_edge_rect): #if moving right and at edge and enemy overlpa with yellow rect
                self.playerx = cur_plat.right_edge_rect.left - self.SpriteWidth 
                self.Player_Rect.topleft = self.Sprite_rect_pos()
                player_to_right = (player.playerx + player.SpriteWidth * 0.5) > (self.playerx + self.SpriteWidth * 0.5)
                if in_aggro and player_to_right and self.touch_ground:            
                    if self._try_gap_jump(+1, cur_plat) == False:                 #if simulation says enemy is able to jump gap make enemy jump gap 
                        self._start_return_to_center(cur_plat)               #otherwise make enemy try return to middle     
                else:                                                             
                    self.direction = -1                                         

            if self.direction < 0 and cur_plat.left_edge_rect and self.Player_Rect.colliderect(cur_plat.left_edge_rect):    #moving left
                self.playerx = cur_plat.left_edge_rect.right
                self.Player_Rect.topleft = self.Sprite_rect_pos()
                player_to_left = (player.playerx + player.SpriteWidth * 0.5) < (self.playerx + self.SpriteWidth * 0.5)
                if in_aggro and player_to_left and self.touch_ground:
                    if self._try_gap_jump(-1, cur_plat) == False:
                        self._start_return_to_center(cur_plat)
                else:
                    self.direction = 1

        #Gravity
        if self.touch_ground == False: #only if airborne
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

    def draw(self, screen, offset): 
        screen.blit(self.Player_Color, (self.playerx - offset.x, self.playery - offset.y))  #Enemy sprite

        #HEALTH BAR
        bar_w = self.SpriteWidth                
        bar_h = 6                                     
        x = self.playerx - offset.x            
        y = self.playery - 10 - offset.y              
        hp = max(0, min(self.health, self.player_maxhp)) #makes sure hp within max hp and not below 0
        ratio = hp / self.player_maxhp if self.player_maxhp > 0 else 0 

        pygame.draw.rect(screen, RED,   (x, y, bar_w, bar_h))                 
        pygame.draw.rect(screen, GREEN, (x, y, int(bar_w * ratio), bar_h))    

        if self.show_aggro: #draws aggro radius
            aggroradius_x = int(self.playerx + self.SpriteWidth // 2 - offset.x) 
            aggroradius_y = int(self.playery + self.SpriteHeight // 2 - offset.y)
            pygame.draw.circle(screen, BLUE, (aggroradius_x, aggroradius_y), self.aggro_radius, 1)
        self.draw_Primary(screen, offset) #draws attack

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
        totdistance = (distancex**2 + distancey**2)**1/2
        if closestenemy is None or totdistance < best_totdistance: 
            closestenemy = x 
            best_totdistance = totdistance  
    return closestenemy 


health_bar = Healthbar(30, 25, 300, 10)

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

camera  = Camera(player)
follow = Follow(camera, player)
border = Border(camera, player)
auto = Auto(camera, player)
camera.setmethod(follow)
crossed = False

#WORLDEDITOR
EDITOR_ENABLED = False
editor_selected = None  #currently selected platform
editor_drag_offset = (0, 0)  #distance of mouse to topleft of platform (keeps mouse on the part you clicked on platform instead of snapping topleft)

def world_mouse(camera): #position of mouse during camera movement
    mousex, mousey = pygame.mouse.get_pos()
    return mousex + camera.offset.x, mousey + camera.offset.y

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

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN and event.key == pygame.K_l:  #Editor toggle
            EDITOR_ENABLED = not EDITOR_ENABLED
            editor_selected = None
        if EDITOR_ENABLED and event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:  #cancel selection (Esc)
            editor_selected = None
        if EDITOR_ENABLED and event.type == pygame.KEYDOWN and event.key == pygame.K_b:  #add platform at mouse position
            world_x_coord, world_y_coord = world_mouse(camera)
            width = 200
            height = 200
            p = create_platform_at(Level_list[current_level], world_x_coord - width//2, world_y_coord - height//2, width, height)
            editor_selected = p #currentplat selected
            editor_drag_offset = (world_x_coord - p.platformleftx, world_y_coord - p.platformtop)
        if EDITOR_ENABLED and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  #if left mouse button clicked Platform Select
            world_x_coord, world_y_coord = world_mouse(camera)
            picked = None
            for p in platforms:
                if p.Hitbox_Rect.collidepoint(world_x_coord, world_y_coord): #if mouse in plat hibox
                    editor_selected = p
                    editor_drag_offset = (world_x_coord - p.platformleftx, world_y_coord - p.platformtop)
                    break
        if EDITOR_ENABLED and event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if editor_selected is not None:
                sync_platform_to_level(Level_list[current_level], editor_selected)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                camera.setmethod(follow)
            elif event.key == pygame.K_2:
                camera.setmethod(auto)
            elif event.key == pygame.K_3:
                camera.setmethod(border)
            elif event.key == pygame.K_n: #SHORTCUT TO SWITCH TO NEXT LEVEL DELETE LATER
                current_level = (current_level + 1) % len(Level_list)
                platforms, player, enemies, goals = load_level(Level_list[current_level])
                camera = Camera(player)
                follow = Follow(camera, player)
                camera.setmethod(follow)

    previous_top = player.playery
    for x in enemies:  
        x.Roam(player)  
    keys = pygame.key.get_pressed()
    player.movement(keys)
    player.grapple_input(keys, enemies)   
    player.grapple_update()      


    if EDITOR_ENABLED and editor_selected is not None and pygame.mouse.get_pressed()[0]:  #if currently held left mouse button change platform coords
        world_x_coord, world_y_coord = world_mouse(camera)
        new_x = int(world_x_coord - editor_drag_offset[0])
        new_y = int(world_y_coord - editor_drag_offset[1])
        p = editor_selected
        p.platformleftx = new_x
        p.platformtop   = new_y
        p.platformbottom = p.platformtop + p.platformheight
        p.platformrightx = p.platformleftx + p.platformwidth
        p.Drawn_Platform_Rect.topleft = (p.platformleftx, p.platformtop)
        plat_hitbox = pygame.Rect(0, 0, p.platformwidth, p.platformheight)
        p.Hitbox_Rect = pygame.Rect(p.Drawn_Platform_Rect.x + plat_hitbox.x, p.Drawn_Platform_Rect.y + plat_hitbox.y, plat_hitbox.w, plat_hitbox.h)

    player.playerx += player.hor_velocity
    player.Player_Rect.topleft = player.Sprite_rect_pos()
    for p in platforms:
        player.Platform_Collision_H(p)
    player.Player_Rect.topleft = player.Sprite_rect_pos()

    player.playery += player.vert_velocity
    player.Player_Rect.topleft = player.Sprite_rect_pos()

    landed = False
    for p in platforms:
        if player.Platform_Collision_V(p, previous_top):
            if player.vert_velocity == 0 and player.playery + player.SpriteHeight == p.Hitbox_Rect.top: #if player standing on platform
                landed = True
 

    player.touch_ground = landed

    for x in goals:
        if player.Player_Rect.colliderect(x):
            current_level = (current_level + 1)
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
        if player.Attack_Collision(p): 
            hit_something = True 
            break

    if hit_something == False: #ensure only one hit is registered not multiple (e.g. hit two enemies same time or platform and enemies)
        for x in enemies:
            if player.Attack_Collision_Enemy(x):
                hit_something = True  
                x.health -= player.Primary_damage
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
            player.take_damage(x.Primary_damage, x.attack_direction)
            break

    if landed:                               
        player.extra_jumps = player.max_extra_jumps
    
    if player.health <= 0:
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

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

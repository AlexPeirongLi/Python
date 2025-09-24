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
between_plat = False

pygame.init()
vec = pygame.math.Vector2 #added for camera allows maths operations with vectors

class Camera:
    def __init__(self, player):
        self.player = player
        self.offset = vec(0,0)
        self.offset_float = vec(0,0)
        self.Display_W, self.Display_H = pygame.display.get_surface().get_size()
        self.CONST = vec(-self.Display_W // 2 + player.SpriteWidth // 2, -self.Display_H // 2 + player.SpriteHeight // 2)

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
            pygame.draw.rect(screen, YELLOW,pygame.Rect(self.left_edge_rect.x - offset.x, self.left_edge_rect.y - offset.y, self.left_edge_rect.w, self.left_edge_rect.h))
        else:
            self.left_edge_rect = None

        #RIGHT BAR
        right_stop = self._border_stop_y(right_x, self.borderwidth, platforms)
        right_h = max(0, border_top - right_stop)

        if right_h > 0:
            self.right_edge_rect = pygame.Rect(right_x, border_top - right_h, self.borderwidth, right_h)
            pygame.draw.rect(screen, YELLOW,pygame.Rect(self.right_edge_rect.x - offset.x, self.right_edge_rect.y - offset.y, self.right_edge_rect.w, self.right_edge_rect.h))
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
        
        #MOVEMENT
        self.hor_velocity = 0
        self.vert_velocity = 0
        self.vert_velocity_max = 10
        self.platforms = platforms
        self.touch_ground = True
        self.direction_facing = "right"
        self.speed_cap = 5
        self.flying = False  #without it player will instantly change direction
        self.flying_vel_threshold = 2
        self.max_extra_jumps = 1          
        self.extra_jumps = self.max_extra_jumps  #how many extra jumps available
        self.jump_held = False #ensures double jump only occurs when W is tapped not held

        #ATTACKS
        self.occupied = False #if currently attacking cant attack again
        self.attack_cooldown = 0   # start ready
        self.attack_duration = 10
        self.attack_direction = "right" #locks attack direction
        self.Primary_width = 100
        self.Primary_height = 30
        self.Primary_damage = 20
        self.knockback_frames = 0                 
        self.bounce_speed = 7.5 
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
            self.knockback_frames -= 1                    
            # ignore A/D and W/S during knockback         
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
                     
        if keys[pygame.K_w] and not self.jump_held:#W tapped
            if self.touch_ground:        #if on ground normal jump if in air do double jump                               
                self.touch_ground = False                             
                self.vert_velocity = Jump_velocity                   
            elif self.extra_jumps > 0:                              
                self.vert_velocity = Jump_velocity               
                self.extra_jumps -= 1                           

        self.jump_held = keys[pygame.K_w] #updates if w being held down back to false when not being held down so only first input of W counted as only false for first input 

        if self.touch_ground == False:
            self.vert_velocity += Gravity
            if self.vert_velocity > Terminal_velocity:
                self.vert_velocity = Terminal_velocity
            
        if abs(self.hor_velocity) > self.flying_vel_threshold:
            self.flying = True
        else:
            self.flying = False

        # NOTE: positions updated per-axis in main loop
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
            self.attack_frame = self.attack_duration  
            self.attack_cooldown = 40
            self.attack_direction = self.aim_direction

    def Primarycooldown(self):
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1   #counts down cooldown
        if self.occupied:
            self.attack_frame -= 1  #counts down how long attack lingers
            if self.attack_frame == 0:
                self.occupied = False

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
        if not self.occupied:  #currently attacking?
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
        return atk_mask.overlap(plat.Platform_Mask, offset) is not None
        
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
        if not self.occupied:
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
        return atk_mask.overlap(enemy.Player_Mask, offset) is not None

    def grapple_input(self, keys, enemy):                 
        if keys[pygame.K_l] and not self.grapple_held and not self.is_grappling: #if L was already held and then pressed
            if enemy is None:                 #if there is no enemies exit check
                self.grapple_held = keys[pygame.K_l]
                return
                                                 
            playercentre_x = self.playerx + self.SpriteWidth * 0.5
            playercentre_y = self.playery + self.SpriteHeight * 0.5
            enemycentre_x = enemy.playerx + enemy.SpriteWidth * 0.5 
            enemycentre_y = enemy.playery + enemy.SpriteHeight * 0.5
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

    def grapple_update(self, enemy):                            
        if not self.is_grappling or enemy is None:
            return
                                   
        enemycentre_x = enemy.playerx + enemy.SpriteWidth * 0.5
        enemycentre_y = enemy.playery + enemy.SpriteHeight * 0.5

        if self.grapple_extending:                   
            self.grapple_tip += self.grapple_dir * self.grapple_speed #extend graple
            if (self.grapple_tip - self.grapple_start).length_squared() > (self.grapple_max_length * self.grapple_max_length):
                self.cancel_grapple() #stop grapple extending if above grapple limit
                return
            elif enemy.Player_Rect.collidepoint(int(self.grapple_tip.x), int(self.grapple_tip.y)): #checks if grapple tip has entered the player rect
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
                
            if self.Player_Rect.colliderect(enemy.Player_Rect):
                self.cancel_grapple()

    def cancel_grapple(self):                            
        self.is_grappling = False
        self.grapple_extending = False
        self.grapple_pulling = False

        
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

        # Jumping across gaps while chasing
        self.jump_hspeed = 3.5   # horizontal speed during jump  # added
        self.max_land_height_diff = 240  # how far up/down we can land (px)  # added

        
        self.Enemy_Right_Attack = pygame.image.load("Attack_Right.png").convert_alpha()
        self.Enemy_Right_Attack = pygame.transform.scale(self.Enemy_Right_Attack, (self.Primary_width, self.Primary_height))
        self.Enemy_Attack_Right_Mask = pygame.mask.from_surface(self.Enemy_Right_Attack)
        self.Enemy_Attack_Right_Rect = self.Enemy_Right_Attack.get_rect()

        self.Enemy_Left_Attack = pygame.image.load("Attack_Left.png").convert_alpha() 
        self.Enemy_Left_Attack = pygame.transform.scale(self.Enemy_Left_Attack, (self.Primary_width, self.Primary_height)) 
        self.Enemy_Attack_Left_Mask = pygame.mask.from_surface(self.Enemy_Left_Attack) 
        self.Enemy_Attack_Left_Rect = self.Enemy_Left_Attack.get_rect()  

        self.Enemy_Down_Attack = pygame.image.load("Attack_Down.png").convert_alpha()
        self.Enemy_Down_Attack = pygame.transform.scale(self.Enemy_Down_Attack, (self.Primary_height, self.Primary_width))
        self.Enemy_Attack_Down_Mask = pygame.mask.from_surface(self.Enemy_Down_Attack)
        self.Enemy_Attack_Down_Rect = self.Enemy_Down_Attack.get_rect()

        self.Enemy_Up_Attack = pygame.image.load("Attack_Up.png").convert_alpha() 
        self.Enemy_Up_Attack = pygame.transform.scale(self.Enemy_Up_Attack, (self.Primary_height, self.Primary_width))
        self.Enemy_Attack_Up_Mask = pygame.mask.from_surface(self.Enemy_Up_Attack)
        self.Enemy_Attack_Up_Rect = self.Enemy_Up_Attack.get_rect()  

    # --- Gap jump helpers (physics-based reach) ---
    def _max_jump_dx(self, delta_y):                              # added
        """                                                        # added
        Given vertical difference to landing surface (delta_y px), # added
        return max horizontal reach at speed self.jump_hspeed.     # added
        """                                                        # added
        v0 = Jump_velocity      # negative (up)                     # added
        g  = Gravity            # positive                          # added
        disc = v0*v0 + 2*g*delta_y                                  # added
        if disc < 0:                                                # added
            return 0.0                                              # added
        t = (-v0 + math.sqrt(disc)) / g                             # added
        if t <= 0:                                                  # added
            return 0.0                                              # added
        return self.jump_hspeed * t                                 # added

    def _find_landing_platform(self, direction, exclude_platform=None):     # added
        """                                                                # added
        Look ahead in 'direction' (+1 right, -1 left) for a platform       # added
        whose TOP we can land on. Skips exclude_platform.                  # added
        """                                                                # added
        feet_y = self.playery + self.SpriteHeight                          # added
        best = None                                                        # added
        best_dx = None                                                     # added

        start_right = self.playerx + self.SpriteWidth                      # added
        start_left  = self.playerx                                         # added

        for p in self.platforms:                                           # added
            if p is exclude_platform:                                      # added
                continue                                                   # added

            top = p.Hitbox_Rect.top                                        # added
            delta_y = top - feet_y  # + below us, - above us               # added
            if abs(delta_y) > self.max_land_height_diff:                   # added
                continue                                                   # added

            if direction > 0:                                              # added
                dx = p.Hitbox_Rect.left - start_right                      # added
            else:                                                          # added
                dx = start_left - p.Hitbox_Rect.right                      # added

            if dx < 0:                                                     # added
                continue  # platform is behind us                          # added

            max_dx = self._max_jump_dx(delta_y)                            # added
            if dx <= max_dx:                                               # added
                if best is None or dx < best_dx:                           # added
                    best = p                                               # added
                    best_dx = dx                                           # added

        return best                                                        # added

    def _try_gap_jump(self, direction, from_platform):                     # added
        """                                                                # added
        If there is a landable platform ahead, start a jump toward it.     # added
        Returns True if we committed to a jump.                            # added
        """                                                                # added
        landing = self._find_landing_platform(direction, from_platform)    # added
        if landing is None:                                                # added
            return False                                                   # added

        self.touch_ground = False                                          # added
        self.vert_velocity = Jump_velocity                                 # added
        self.hor_velocity = self.jump_hspeed * direction                   # added

        # tiny nudge off the edge to avoid re-colliding with the bar       # added
        self.playerx += 2 * direction                                      # added
        self.Player_Rect.topleft = self.Sprite_rect_pos()                  # added
        return True                                                        # added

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

    def _standing_on_platform(self): #checks if currently standing on platform
        feet_y = self.playery + self.SpriteHeight
        for p in self.platforms:
            box = p.Hitbox_Rect #collision box
            if (self.playerx + self.SpriteWidth > box.left and self.playerx < box.right and abs(feet_y - box.top) <= 1): #if horizontally overlpaping and standing on surface (1 pixel tolerance)
                return p #retursn which platform currently being stood on
        return None

    def Roam(self,player):
        # centers for distance check
        enemycentre_x = self.playerx + self.SpriteWidth  * 0.5  
        enemycentre_y = self.playery + self.SpriteHeight * 0.5  
        playercentre_x = player.playerx + player.SpriteWidth  * 0.5  
        playercentre_y = player.playery + player.SpriteHeight * 0.5

        dx = playercentre_x - enemycentre_x   #difference in x
        dy = playercentre_y - enemycentre_y   #difference in y
        in_aggro = (dx*dx + dy*dy) <= (self.aggro_radius * self.aggro_radius)
        self.Attack_decide(player)

        if in_aggro:  #Face and move toward player's x 
            self.direction = 1 if playercentre_x > enemycentre_x else -1 
            self.hor_velocity = self.chase_speed * self.direction   
        else: 
            #Normal patrol 
            self.direction_facing = "right" if self.direction > 0 else "left"   #Only in patrol mode
            self.hor_velocity = self.patrol_speed * self.direction

        self.playerx += self.hor_velocity
        self.Player_Rect.topleft = self.Sprite_rect_pos()
        hit_wall = False
        for p in self.platforms:
            if self.Platform_Collision_H(p):
                hit_wall = True
        if hit_wall:
            self.direction *= -1 #changes hor direction if collided

        # Edge bars: at an edge while walking                         # added
        cur_plat = self._standing_on_platform()                       # added
        if cur_plat is not None:                                      # added
            hit_right_edge = (self.direction > 0 and                 # added
                              cur_plat.right_edge_rect and           # added
                              self.Player_Rect.colliderect(cur_plat.right_edge_rect))  # added
            hit_left_edge  = (self.direction < 0 and                 # added
                              cur_plat.left_edge_rect and            # added
                              self.Player_Rect.colliderect(cur_plat.left_edge_rect))   # added

            if hit_right_edge or hit_left_edge:                      # added
                # snap to edge                                       # added
                if hit_right_edge:                                   # added
                    self.playerx = cur_plat.right_edge_rect.left - self.SpriteWidth  # added
                else:                                                # added
                    self.playerx = cur_plat.left_edge_rect.right     # added
                self.Player_Rect.topleft = self.Sprite_rect_pos()    # added

                # figure which way the player is                     # added
                toward_player_dir = 1 if playercentre_x > (self.playerx + self.SpriteWidth * 0.5) else -1  # added

                # If chasing AND edge is toward the player, try a jump # added
                if in_aggro and ((hit_right_edge and toward_player_dir > 0) or  # added
                                 (hit_left_edge  and toward_player_dir < 0)):    # added
                    if self._try_gap_jump(toward_player_dir, cur_plat):         # added
                        pass  # committed to a jump                             # added
                    else:                                                       # added
                        self.direction *= -1  # no valid landing ahead, turn    # added
                else:                                                           # added
                    self.direction *= -1  # not chasing that way, turn          # added

        #Gravity
        if not self.touch_ground: #only if airborne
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


health_bar = Healthbar(30, 25, 300, 10)

screen_size_x = 700
screen_size_y = 500
half_screen_size_x = screen_size_x / 2
half_screen_size_y = screen_size_y / 2

size = (screen_size_x, screen_size_y)
screen = pygame.display.set_mode(size, pygame.RESIZABLE)
pygame.display.set_caption("My Game")

done = False
clock = pygame.time.Clock()

platforms = [
    Platform(0, 350, 200, 200),
    Platform(250, 370, 500, 10),
    Platform(400, 170, 10, 500),
    Platform(100, 100, 10, 500)
]

player = Player(150, 340, platforms)
player.Player_Rect.topleft = player.Sprite_rect_pos()

enemy = Melee_Enemy(300, 200, platforms)
enemy.Player_Rect.topleft = enemy.Sprite_rect_pos()

camera  = Camera(player)
follow = Follow(camera, player)
border = Border(camera, player)
auto = Auto(camera, player)
camera.setmethod(follow)

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                camera.setmethod(follow)
            elif event.key == pygame.K_2:
                camera.setmethod(auto)
            elif event.key == pygame.K_3:
                camera.setmethod(border)


    previous_top = player.playery
    enemy.Roam(player)
    keys = pygame.key.get_pressed()
    player.movement(keys)
    player.grapple_input(keys, enemy)     # <-- ADDED
    player.grapple_update(enemy)          # <-- ADDED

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

    # attacks
    player.Primary_attack(keys)
    player.Primarycooldown()
    
    hit_something = False

    for p in platforms:
        if player.Attack_Collision(p):
            hit_something = True 
            break

    if not hit_something and player.Attack_Collision_Enemy(enemy): 
        hit_something = True
        enemy.health -= player.Primary_damage  

    if hit_something: 
        player.attack_cooldown = player.attack_frame  #rewards player by resetting cooldown
        if player.attack_direction == "right":
            player.hor_velocity = -player.bounce_speed
            player.knockback_frames = 10
        elif player.attack_direction == "left":
            player.hor_velocity = player.bounce_speed
            player.knockback_frames = 10
        elif player.attack_direction == "down":
            player.vert_velocity = -12
            player.touch_ground = False
        elif player.attack_direction == "up":
            player.vert_velocity = 12
            player.touch_ground = False
    

    if landed:                               
        player.extra_jumps = player.max_extra_jumps
    camera.scroll()
    screen.fill(BLACK)
    for p in platforms:
        p.draw(screen, camera.offset, platforms)
    player.draw(screen, camera.offset)
    enemy.draw(screen, camera.offset)
    health_bar.draw(screen, player.health, player.player_maxhp)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

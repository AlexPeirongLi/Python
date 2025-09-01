import pygame
import math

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
#THROUGH PLATFORMS CAN GO UNDERNEATH
class Platform:
    def __init__(self, platformleftx, platformtop, platformwidth, platformheight):
        self.platformleftx = platformleftx
        self.platformtop = platformtop
        self.platformwidth = platformwidth
        self.platformheight = platformheight
        self.platformbottom = platformtop - platformheight  #don't want to teleport player above platform when walking under it
        self.platformrightx = platformleftx + platformwidth
        #Platform
        self.Platform_Sprite = pygame.image.load("Platform.png").convert_alpha()
        self.Platform_Sprite = pygame.transform.scale(self.Platform_Sprite, (self.platformwidth, self.platformheight))
        self.Platform_Mask = pygame.mask.from_surface(self.Platform_Sprite)
        self.Platform_Rect = self.Platform_Sprite.get_rect(topleft=(platformleftx, platformtop)) #Sets intial positon of platform
        #self.PlatformX_From_Centre = half_screen_size_x - self.Platform_Rect.centre[0] #X coordinate distance of sprite from centre of screen
        #self.PlatformY_From_Centre = half_screen_size_y - self.Platform_Rect.centre[1]
    
    def draw(self,screen):
        screen.blit(self.Platform_Sprite, self.Platform_Rect.topleft)
    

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
        #ATTACKS
        self.occupied = False #if currently attacking cant attack again
        self.attack_cooldown = 20
        self.attack_duration = 10
        self.attack_direction = "right" #locks attack direction
        self.Primary_width = 100
        self.Primary_height = 30
        self.Primary_damage = 20
        self.knockback_frames = 0                 
        self.bounce_speed = 7.5 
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
        spritex = self.playerx + (self.player_width - self.SpriteWidth) / 2
        spritey = self.playery
        return spritex, spritey

    def draw(self, screen):
        pygame.draw.rect(screen, RED, [self.playerx, self.playery, self.player_width, self.player_height], 0)
        spritex = self.playerx + (self.player_width - self.SpriteWidth) / 2
        spritey = self.playery
        screen.blit(self.Player_Color, (spritex, spritey))

        if self.occupied:
            self.draw_Primary(screen)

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

        if self.knockback_frames > 0:                   
            self.knockback_frames -= 1                    
            # ignore A/D and W/S during knockback         
            if self.touch_ground == False:             
                self.vert_velocity += Gravity           
                if self.vert_velocity > Terminal_velocity:
                    self.vert_velocity = Terminal_velocity
            self.playery += self.vert_velocity            
            self.playerx += self.hor_velocity         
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
                    
        if keys[pygame.K_w] and self.touch_ground == True:
            self.touch_ground = False
            self.vert_velocity = Jump_velocity  

        if self.touch_ground == False:
            self.vert_velocity += Gravity
            if self.vert_velocity > Terminal_velocity:
                self.vert_velocity = Terminal_velocity
            
        if abs(self.hor_velocity) > self.flying_vel_threshold:
            self.flying = True
        else:
            self.flying = False

        self.playery += self.vert_velocity
        self.playerx += self.hor_velocity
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


    def draw_Primary(self, screen):
        if self.attack_direction == "right":
            attackcordx = self.playerx + 30
            attackcordy = self.playery + 13
            screen.blit(self.Player_Right_Attack, (attackcordx, attackcordy))
            self.Attack_Right_Rect.x = attackcordx
            self.Attack_Right_Rect.y = attackcordy #JUST CHANGED
        elif self.attack_direction == "left":
            attackcordx = self.playerx - self.Primary_width - 20
            attackcordy = self.playery + 13
            screen.blit(self.Player_Left_Attack, (attackcordx, attackcordy))
            self.Attack_Left_Rect.x = attackcordx
            self.Attack_Left_Rect.y = attackcordy
        elif self.attack_direction == "down":
            attackcordx = self.playerx - 7
            attackcordy = self.playery + self.player_height
            screen.blit(self.Player_Down_Attack, (attackcordx, attackcordy))
            self.Attack_Down_Rect.x = attackcordx
            self.Attack_Down_Rect.y = attackcordy
        elif self.attack_direction == "up":
            attackcordx = self.playerx - 7
            attackcordy = self.playery - self.player_height - 60
            screen.blit(self.Player_Up_Attack, (attackcordx, attackcordy))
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
        offset = (plat.Platform_Rect.x - atk_rect.x, plat.Platform_Rect.y - atk_rect.y)
        overlap_result = atk_mask.overlap(plat.Platform_Mask, offset)
        
        if overlap_result is not None:
            return True
        else:
            return False
        
    def Platform_Collision(self, plat, previous_top):
        previous_bottom = previous_top + self.player_height
        current_bottom  = self.playery + self.player_height
        if not (self.vert_velocity >= 0 and previous_bottom <= plat.Platform_Rect.top <= current_bottom): #player needs to be falling and cross platform
            return False #exits check if requirements not met
        if (self.playerx + self.player_width) <= plat.Platform_Rect.left: #Player between platforms
            return False
        if self.playerx >= plat.Platform_Rect.right:
            return False
        #offset_x = plat.Platform_Rect.x - self.Player_Rect.x
        #offset_y = plat.Platform_Rect.y - self.Player_Rect.y
        #if not self.Player_Mask.overlap(plat.Platform_Mask, (offset_x, offset_y)): #if sprites dont collide exit check
        #    return False
        self.playery = plat.Platform_Rect.top - self.player_height
        self.vert_velocity = 0
        self.touch_ground = True
        self.Player_Rect.topleft = self.Sprite_rect_pos()
        return True
    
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

health_bar = Healthbar(30, 25, 300, 10)

screen_size_x = 700
screen_size_y = 500
half_screen_size_x = screen_size_x / 2
half_screen_size_y = screen_size_y / 2

size = (screen_size_x, screen_size_y)
screen = pygame.display.set_mode(size)
 
pygame.display.set_caption("My Game")
 
# Loop until the user clicks the close button.
done = False

clock = pygame.time.Clock()
#THROUGH PLATFORM    
platforms = [
    Platform(100, 400, 200, 10),
    Platform(200, 370, 500, 10),
    Platform(400, 170, 10, 500),
    Platform(100, 100, 10, 500)
]
player = Player(150, 340, platforms)

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
 
    # --- Game logic should go here
    # --- Screen-clearing code goes here
    # If you want a background image, replace this clear with blit'ing the
    # background image.
    previous_top = player.playery #previous y position

    keys = pygame.key.get_pressed()
    player.movement(keys)
    player.Player_Rect.topleft = player.Sprite_rect_pos()
    player.touch_ground = False
    for p in platforms:
        if player.Platform_Collision(p, previous_top):
            break
    player.Primary_attack(keys)
    player.Primarycooldown()
    screen.fill(BLACK)
    for p in platforms:
        p.draw(screen)



    for p in platforms:
        if player.Attack_Collision(p) == True:
            player.attack_cooldown = player.attack_frame #rewards player for hitting target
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
    
    player.draw(screen)
    health_bar.draw(screen, player.health, player.player_maxhp)
    print(player.direction_facing)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()


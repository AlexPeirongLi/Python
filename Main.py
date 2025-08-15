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
    def __init__(self, playerx, playery, health, platforms):
        self.playerx = playerx
        self.playery = playery
        self.health = health
        self.player_height = 50
        self.player_width = 10
        #MOVEMENT
        self.hor_velocity = 0
        self.vert_velocity = 0
        self.platforms = platforms
        self.touch_ground = True
        self.direction_facing = "right"
        self.speed_cap = 5
        self.flying = False  #without it player will instantly change direction 
        #ATTACKS
        self.occupied = False #if currently attacking cant attack again
        self.attack_cooldown = 30
        self.attack_duration = 10
        self.Primary_width = 50
        self.Primary_height = 15
        self.Primary_damage = 20
        #PLAYER Sprite
        self.SpriteWidth = 50
        self.SpriteHeight = 50
        self.Player_Green_Sprite = pygame.image.load("Player_GREEN_Facing_Right.png").convert_alpha()
        self.Player_Green_Sprite = pygame.transform.scale(self.Player_Green_Sprite, (self.SpriteWidth, self.SpriteHeight))
        self.Player_Red_Sprite = pygame.image.load("Player_RED_Facing_Right.png").convert_alpha()
        self.Player_Red_Sprite = pygame.transform.scale(self.Player_Red_Sprite, (self.SpriteWidth, self.SpriteHeight))
        self.Player_Mask = pygame.mask.from_surface(self.Player_Green_Sprite)
        self.Player_Rect = self.Player_Green_Sprite.get_rect() #Rectangular dimensions of sprite
        self.Player_Color = self.Player_Green_Sprite
    
    def rect_pos(self):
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
            if self.hor_velocity < 1 and self.flying == False:
                self.hor_velocity = 1
            elif self.hor_velocity < self.speed_cap and self.flying == True:
                self.hor_velocity += 1
        
        if keys[pygame.K_a]:
            self.direction_facing = "left"
            if self.hor_velocity > -1 and self.flying == False:
                self.hor_velocity = -1
            elif self.hor_velocity > -self.speed_cap and self.flying == True:
                self.hor_velocity -= 1

        if keys[pygame.K_w] and self.touch_ground == True:
            self.touch_ground = False
            self.vert_velocity = Jump_velocity  

        if self.touch_ground == False:
            self.vert_velocity += Gravity
            if self.vert_velocity > Terminal_velocity:
                self.vert_velocity= Terminal_velocity
            
        
        if abs(self.hor_velocity) > 1.1:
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

    def Primarycooldown(self):
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1

        if self.occupied:
            self.attack_frame -= 1
            if self.attack_frame == 0:
                self.occupied = False


    def draw_Primary(self, screen):
        global attackcordx, attackcordy
        if self.direction_facing == "right":
            attackcordx = self.playerx + 10
            attackcordy = self.playery - 2
        else:
            attackcordx = self.playerx - self.Primary_width
            attackcordy = self.playery - 2
        rect = pygame.Rect(attackcordx, attackcordy, self.Primary_width, self.Primary_height) #Rect() = box in which the ellipse fits
        pygame.draw.ellipse(screen, YELLOW, rect)

    #ITEM = ENEMY AND WALLS CHANGE PLATFORM LOOP TO APPEND THEIR X COORDINATES TO ARRAY ITEM
    #def attack_collision(self):
        #if attackcordx <= itemx <= attackcordx + self.Primary_width and self.direction_facing == "left" and :
        #   
        #if attackcordx <= itemx <= attackcordx - self.Primary_width and self.direction_facing == "righ":
        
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
    Platform(200, 350, 200, 10)
]
player = Player(150, 340, 100, platforms)





while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
 
    # --- Game logic should go here
    # --- Screen-clearing code goes here
    # If you want a background image, replace this clear with blit'ing the
    # background image.
    screen.fill(BLACK)
    keys = pygame.key.get_pressed()
    player.movement(keys)

    player.Player_Rect.topleft = player.rect_pos()
    player.touch_ground = False

    for p in platforms:
        offset_x = p.Platform_Rect.x - player.Player_Rect.x   #(.x give leftmost x coord)
        offset_y = p.Platform_Rect.y - player.Player_Rect.y   #(.y gives topmost y coord)
        Collision_Point_Player_Platform = player.Player_Mask.overlap(p.Platform_Mask, (offset_x, offset_y))
        if Collision_Point_Player_Platform:
            player.playery = p.Platform_Rect.top - player.player_height
            player.vert_velocity = 0
            player.touch_ground = True
            player.Player_Rect.topleft = player.rect_pos()
            break #Stop checking if on ground after on ground
    
    for p in platforms:
        p.draw(screen)

    player.Primary_attack(keys) #DO I NEED TO DO CALL ALL FUNCTONS OR INITIALISE
    player.Primarycooldown()
    player.draw(screen)
    if player.occupied:
        player.draw_Primary(screen)



    
    #screen.blit(Platform_Sprite,(PlatformX_From_Centre, PlatformY_From_Centre))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()


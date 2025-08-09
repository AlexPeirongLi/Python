import pygame
import math

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 255, 255)

#PLAYER size
player_height = 10
playery = 190
playerx = 190
#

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

class Player:
    def __init__(self, playerx, playery, health, platforms):
        self.playerx = playerx
        self.playery = playery
        self.health = health
        #MOVEMENT
        self.hor_velocity = 0
        self.velocity = 0
        self.player_bottom = self.playery + player_height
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


    def draw(self, screen):
        pygame.draw.rect(screen, RED, [self.playerx, self.playery, 10, player_height], 0)
        for platform in self.platforms: #iteration to draw many platforms
            pygame.draw.rect(screen, GREEN, [platform.platformleftx, platform.platformtop, 
                                         platform.platformwidth, platform.platformheight], 0)
        
    def detect_ground(self):  
        self.touch_ground = False
        for platform in self.platforms:  
            if (self.playerx > platform.platformleftx and 
                self.playerx < platform.platformrightx and 
                self.playery + player_height >= platform.platformtop and 
                self.playery + player_height <= platform.platformtop + 10): #leniency so that if character is slight below the floor does not teleport through
                
                self.touch_ground = True
                self.playery = platform.platformtop - player_height
                break #without break afterfinding platform checks other platforms if platforms share x coordinated player teleports between them
           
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
            self.velocity = -10  # Gravity effect

        if not self.touch_ground:
            self.velocity += 1
        else:
            self.velocity = 0
        
        if abs(self.hor_velocity) > 1.1:
            self.flying = True
        else:
            self.flying = False

        self.playery += self.velocity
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
        

size = (700, 500)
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
player = Player(150, 390, 100, platforms)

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
    player.detect_ground()
    player.Primary_attack(keys)
    player.Primarycooldown()
    player.draw(screen)
    if player.occupied:
        player.draw_Primary(screen)

    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()


from cmath import phase

from paramettre import *
from random import randint
import os 
import pygame


folder = os.path.dirname(__file__)

class attack_select():
    def __init__(self, obstacles,ball_line, ball_line_down_attack,suivie_attack, rebond,ball_sin,ball_sin_d,Ball_sinus_b, Ball_sinus_h,line_attack):
        self.obstacles=obstacles #set integrates the attacks into the attack selection /!\ just remember to insert every attacks into the class and object's parameter
        self.ball_line=ball_line
        self.ball_line_down=ball_line_down_attack
        self.suivie_attack = suivie_attack
        self.rebond=rebond
        self.ball_sin=ball_sin
        self.ball_sin_d=ball_sin_d
        self.Ball_sinus_b=Ball_sinus_b
        self.Ball_sinus_h=Ball_sinus_h
        self.index1 = randint(0, 3)
        self.index2 = randint(0, 3)
        

        self.last_move = pygame.time.get_ticks()
        self.attack_choice = 1  # keep the current pattern active
        self.last_attack_choice=self.attack_choice

    def select_attack(self, screen, player,boss):
        current_time = pygame.time.get_ticks()

        if boss.boss_health > boss.boss_total / 2:
                # Every 3 seconds, pick a new pattern
            if (current_time - self.last_move) > 5000:
                self.attack_choice = randint(1, 3)
                self.index1 = randint(0, 3)
                self.index2 = randint(0, 3)
                self.last_move = current_time
            if self.attack_choice == 1:
                for obj in self.obstacles:
                    obj.draw_and_pattern(screen)
                    obj.affect_player(player)

            elif self.attack_choice == 2:
                # only pick a new x_start when the attack choice just changed
                if self.last_attack_choice != 2:
                    min_distance = 100  # min distance from player
                    max_attempts = 10
                    for _ in range(max_attempts):
                        x_start = randint(50, 850 - (self.ball_line.number_of_balls * self.ball_line.spacing))
                        if abs(x_start - player.x) > min_distance:
                            break

                    # reset horizontal positions of the balls, keep current y
                    for i, ball in enumerate(self.ball_line.balls):
                        ball.x = x_start + i * self.ball_line.spacing
            
                # then just draw and move the line normally
                self.ball_line.draw_and_pattern(screen)
                self.ball_line.affect_player(player)
                self.ball_line_down.draw_and_pattern(screen)
                self.ball_line_down.affect_player(player)

            elif self.attack_choice == 3: 
            
            
                for obj in self.suivie_attack:
                    obj.draw_and_pattern(screen,player)
                    obj.affect_player(player)
            
            elif self.attack_choice==4:
                for obj in self.rebond:
                    obj.draw_and_pattern(screen,player)
                    obj.affect_player(player)
            
            elif self.attack_choice==5:
                
                # 1. Créer la liste des attaques sinusoïdales
                attacks_to_choose = [
                    self.ball_sin, 
                    self.ball_sin_d, 
                    self.Ball_sinus_b, 
                    self.Ball_sinus_h
                ]
                
                while self.index2 == self.index1:
                    self.index2 = randint(0, 3)
                # 2. Sélectionner deux attaques uniques aléatoirement
                # Nous utilisons 'randint' car 'random' n'est pas importé globalement
                # On génère deux index aléatoires différents pour éviter la duplication.
                
            elif self.attack_choice==6:
                for k in lines_list:
                    k.pattern(screen,player)
                    k.affect_player(player)           

                # 3. Exécuter les deux attaques sélectionnées

                # Attaque 1
                selected_attack_1 = attacks_to_choose[self.index1]
                selected_attack_1.draw_and_pattern(screen)
                selected_attack_1.affect_player(player)

                # Attaque 2
                selected_attack_2 = attacks_to_choose[self.index2]
                selected_attack_2.draw_and_pattern(screen)
                selected_attack_2.affect_player(player)

 


            self.last_attack_choice=self.attack_choice
            self.last_attack_choice=self.attack_choice



        else:
                # Every 3 seconds, pick a new pattern
            if (current_time - self.last_move) > 5000:
                self.attack_choice = randint(1, 6)
                self.index1 = randint(0, 3)
                self.index2 = randint(0, 3)
                self.last_move = current_time
            if self.attack_choice == 1:
                for obj in self.obstacles:
                    obj.draw_and_pattern(screen)
                    obj.affect_player(player)

            elif self.attack_choice == 2:
                # only pick a new x_start when the attack choice just changed
                if self.last_attack_choice != 2:
                    min_distance = 100  # min distance from player
                    max_attempts = 10
                    for _ in range(max_attempts):
                        x_start = randint(50, 850 - (self.ball_line.number_of_balls * self.ball_line.spacing))
                        if abs(x_start - player.x) > min_distance:
                            break

                    # reset horizontal positions of the balls, keep current y
                    for i, ball in enumerate(self.ball_line.balls):
                        ball.x = x_start + i * self.ball_line.spacing
            
                # then just draw and move the line normally
                self.ball_line.draw_and_pattern(screen)
                self.ball_line.affect_player(player)
                self.ball_line_down.draw_and_pattern(screen)
                self.ball_line_down.affect_player(player)

            elif self.attack_choice == 3: 
            
            
                for obj in self.suivie_attack:
                    obj.draw_and_pattern(screen,player)
                    obj.affect_player(player)
            
            elif self.attack_choice==4:
                for obj in self.rebond:
                    obj.draw_and_pattern(screen,player)
                    obj.affect_player(player)
            
            elif self.attack_choice==5:
                
                # 1. Créer la liste des attaques sinusoïdales
                attacks_to_choose = [
                    self.ball_sin, 
                    self.ball_sin_d, 
                    self.Ball_sinus_b, 
                    self.Ball_sinus_h
                ]
                
                while self.index2 == self.index1:
                    self.index2 = randint(0, 3)
                # 2. Sélectionner deux attaques uniques aléatoirement
                # Nous utilisons 'randint' car 'random' n'est pas importé globalement
                # On génère deux index aléatoires différents pour éviter la duplication.
                
            

                # 3. Exécuter les deux attaques sélectionnées

                # Attaque 1
                selected_attack_1 = attacks_to_choose[self.index1]
                selected_attack_1.draw_and_pattern(screen)
                selected_attack_1.affect_player(player)

                # Attaque 2
                selected_attack_2 = attacks_to_choose[self.index2]
                selected_attack_2.draw_and_pattern(screen)
                selected_attack_2.affect_player(player)

            elif self.attack_choice==6:
                for k in lines_list:
                    k.pattern(screen,player)
                    k.affect_player(player)

                    

                
            self.last_attack_choice=self.attack_choice
            self.last_attack_choice=self.attack_choice




class affect_player():
    def affect_player(self, player):
        current_time = pygame.time.get_ticks()

        # Single circle
        if hasattr(self, "circle") and self.circle:
            if self.circle.colliderect(player.rect):
                self._damage_player(player, current_time)

        # Multiple balls
        if hasattr(self, "balls") and self.balls:
            for ball in self.balls:
                if hasattr(ball, "circle") and ball.circle.colliderect(player.rect):
                    self._damage_player(player, current_time)

        # Line attacks
        if hasattr(self, "line") and self.line:
            for line_obj in self.line:
                xS, yS, xF, yF = line_obj.line.xS, line_obj.line.yS, line_obj.line.xF, line_obj.line.yF
                if line_rect_collision(player.rect,(xS, yS),(xF, yF))==True:
                    self._damage_player(player, current_time, line_obj)


    def _damage_player(self, player, current_time, obj=None):
        if obj:
            last_move_attr = obj.last_move
            cooldown_attr = obj.cooldown
        else:
            last_move_attr = self.last_move
            cooldown_attr = self.cooldown
        if current_time - last_move_attr > cooldown_attr:
            player.health -= 1
            dammage_sound.play()
            if obj:
                obj.last_move = current_time
            else:
                self.last_move = current_time

            if player.health <= 2 and not player.low_health_played:
                low_health_sound.play()
                player.low_health_played = True

            if player.health <= 0:
                quit_event = pygame.event.Event(pygame.QUIT)
                pygame.event.post(quit_event)



class Attack_button():
    def __init__(self):
        self.x = 300
        self.y = 300
        self.rect = pygame.Rect(self.x, self.y, 150, 70)
        self.last_move = pygame.time.get_ticks()  # store last move time
        self.cooldown = 1500  # 2 seconds before it can move again


        self.button=os.path.join(folder, "attack_button.png")
        self.attack_button = pygame.image.load(self.button).convert_alpha()
        self.attack_button=pygame.transform.scale(self.attack_button, (150, 70))

    def draw(self, screen, player):
        screen.blit(self.attack_button, self.rect.topleft)
        #pygame.draw.rect(screen, (255, 255, 0), self.rect)

        current_time = pygame.time.get_ticks()

        # Move every 3 seconds or if player touches it, with cooldown
        if (current_time - self.last_move) > 3000:
            self.x = randint(50, 750)
            self.y = randint(500, 700)
            self.rect.topleft = (self.x, self.y)
            self.last_move = current_time  # reset timer
        elif (self.rect.colliderect(player.rect) and current_time - self.last_move > self.cooldown):
            self.x = randint(50, 750)
            self.y = randint(250, 700)
            self.rect.topleft = (self.x, self.y)
            boss.boss_health-=1
            if boss.boss_health==0:
                print("Congratulations! You defeated the boss!")
                quit = pygame.event.Event(pygame.QUIT)
                pygame.event.post(quit)
            


            self.last_move = current_time  # reset timer
            slash_sound.play()  # play slash sound






#creating player class
class player():
    def __init__(self,barrier):
        self.x = 400
        self.y = 500
        self.speed = 7
        self.size = 20
        self.rect = pygame.Rect(self.x, self.y, 20, 30)
        self.dx=0
        self.dy=0
        self.barrier=barrier
        
        self.health=30
        self.circle=pygame.draw.circle(screen,(255,255,255),(self.x+self.size//2,self.y+self.size//2),self.size//2)
        self.low_health_played = False  # flag to track if low health sound has been played

        self.sprite=os.path.join(folder, "player.png")
        self.player_image = pygame.image.load(self.sprite).convert_alpha()
        self.player_image=pygame.transform.scale(self.player_image, (35,45))   

        self.heart=os.path.join(folder, "player_heart.png")
        self.player_heart = pygame.image.load(self.heart).convert_alpha()
        self.player_heart=pygame.transform.scale(self.player_heart, (30, 30))





    def move(self):
        self.dx, self.dy = 0, 0 # direction reset each frame
        # gives the keys to move the player
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.dx -= 1
        if keys[pygame.K_RIGHT]:
            self.dx += 1
        if keys[pygame.K_UP]:
            self.dy -= 1
        if keys[pygame.K_DOWN]:
            self.dy += 1
        # Normalize diagonal movement
        if self.dx != 0 or self.dy != 0:
            self.length = math.sqrt(self.dx**2 + self.dy**2)
            self.dx /= self.length
            self.dy /= self.length

        # Apply movement
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed

        # Keep inside barrier
        self.x = max(self.barrier.x, min(self.barrier.x+self.barrier.width - self.size, self.x))
        self.y = max(self.barrier.y, min(self.barrier.y+self.barrier.height - self.size, self.y))

        #update rect position
        self.rect.topleft=(self.x,self.y)
    
    def draw(self,screen):
        screen.blit(self.player_image, (self.x, self.y-8))
        if pygame.key.get_pressed()[pygame.K_SPACE]:
            pygame.draw.rect(screen, (255, 255, 255), self.rect, 2)  
        for k in range(self.health):
            x = 60 + k * 28  # spacing
            y = 775
            heart_rect = self.player_heart.get_rect(center=(x, y))
            screen.blit(self.player_heart, heart_rect)

    









class barrier():
    def __init__ (self):
        self.x=50
        self.y=250
        self.width=800
        self.height=500
        self.rect=pygame.Rect(self.x,self.y,self.width,self.height)
    def draw(self,screen):
        pygame.draw.rect(screen, (255, 0, 0), (self.x, self.y, self.width, self.height), 5) #the barrier



        

class boss():
    def __init__ (self):
        self.x=300
        self.y=50
        self.size=200
        self.rect=pygame.Rect(self.x,self.y,self.size,self.size)
        self.boss_health=100
        self.boss_total=self.boss_health

        self.sprite_1=os.path.join(folder, "boss_image_1.png")
        self.boss_1_image = pygame.image.load(self.sprite_1).convert_alpha()
        self.boss_1_image=pygame.transform.scale(self.boss_1_image, (self.size,self.size))

        self.sprite_2=os.path.join(folder, "boss_image_2.png")
        self.boss_2_image = pygame.image.load(self.sprite_2).convert_alpha()
        self.boss_2_image=pygame.transform.scale(self.boss_2_image, (self.size,self.size))



        self.song_played=False

        self.phase=1


    def draw(self,screen):
        color=(255,0,255)
        if self.boss_health<=self.boss_total/2:
            screen.blit(self.boss_2_image, self.rect.topleft)
            color=(255,255,0)
            if self.song_played==False:
                half_health_sound.play()
                self.phase=2
                boss.music()
                self.song_played=True

                
            
        else:
            screen.blit(self.boss_1_image, self.rect.topleft)
            self.phase=1

        if self.boss_health<=self.boss_total/4:
            color=(255,0,0)
        for k in range(self.boss_health):
            x = (k * 8)+85 # spacing
            y = 40
            pygame.draw.rect(screen, color, (x, y, 10, 20))  # health bar segment


    def music(self):


        # changer la musique uniquement si la phase change
        if self.phase ==2:
            track2 = bossfight_ost_half
            pygame.mixer.music.stop()           # Stop la musique actuelle
            pygame.mixer.music.load(track2)      # Charger la nouvelle
            pygame.mixer.music.play(-1)         # Jouer en boucle
        elif self.phase == 1:
                track = bossfight_ost
                pygame.mixer.music.load(track)      # Charger la nouvelle
                pygame.mixer.music.play(-1)         # Jouer en boucle

        
       




class obstacle():
    def __init__(self,x,y):
        self.x=x
        self.y=y  
        self.size=25
        self.speed=5
        self.circle=pygame.draw.circle(screen,(255,0,255),(self.x,self.y),self.size)
    
    def draw(self,screen):
        pygame.draw.circle(screen,(255,0,255),(self.x,self.y),self.size)




class line(affect_player):
    def __init__(self):
        #génération des points pour tracage du vecteur
        self.xS=randint(50,850)
        self.yS=randint(250,750)
        self.xF=randint(50,850)
        self.yF=randint(250,750)
        self.last_move=pygame.time.get_ticks()
        self.cooldown=100
        self.time=5000
    
    def draw_line_prevent(self,screen):
        pygame.draw.line(screen,(255,0,0),(self.xS,self.yS),(self.xF,self.yF),5)
        
    def draw_line_attack(self,screen,player):
        pygame.draw.line(screen,(255,0,255),(self.xS,self.yS),(self.xF,self.yF),5)

        if line_rect_collision(player.rect,(self.xS, self.yS),(self.xF, self.yF))==True:
            self._damage_player(player, pygame.time.get_ticks(), self)
            
            
    
    def pattern(self,screen,player=None):
        timing=pygame.time.get_ticks()-self.last_move
        if timing<=1000:
            self.draw_line_prevent(screen)
            warning_sound_effect.play()
        if timing>=1000 and timing<=3000:
            self.draw_line_attack(screen,player)
            warning_sound_effect.stop()
            if timing>=1000 and timing<=2500:
                attack_line_sound_effect.play()
            else:
                attack_line_sound_effect.stop()
        if timing>=3000:
            self.last_move=pygame.time.get_ticks() #resets the timer for a loop
            self.xS=randint(50,850)
            self.yS=randint(250,750)




lines_list=[]
for k in range(20):
    lines_list.append((line())) 


barrier = barrier()
player = player(barrier)
boss=boss()


def line_rect_collision(rect, p1, p2):
    edges = [
        (rect.topleft, rect.topright),
        (rect.topright, rect.bottomright),
        (rect.bottomright, rect.bottomleft),
        (rect.bottomleft, rect.topleft),
    ]

    def ccw(a, b, c):
        return (c[1]-a[1])*(b[0]-a[0]) > (b[1]-a[1])*(c[0]-a[0])

    def intersect(p1, p2, p3, p4):
        return ccw(p1,p3,p4) != ccw(p2,p3,p4) and ccw(p1,p2,p3) != ccw(p1,p2,p4)

    for e1, e2 in edges:
        if intersect(p1, p2, e1, e2):
            return True
    return False

bossfight_ost=os.path.join(folder,"bossfight_ost.mp3")



bossfight_ost_half=os.path.join(folder,"bossfight_ost_half.mp3")
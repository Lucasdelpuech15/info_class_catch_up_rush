import pygame, math,os
from random import randint
from AttaquePhase1 import *
from AttaquePhase2 import*

pygame.init()


button=Attack_button()
# Create 4 moving obstacles
obstacles = []
obstacles2=[]
obstacle3=[]







for _ in range(4):
    base = obstacle(randint(50, 850), randint(250, 750))
    mover = random_move_object(base)
    obstacles.append(mover)

for _ in range(6):
    mover2= Suivie(x_start=randint(50, 850), y_start=randint(250,750), size=25, speed=5)
    obstacles2.append(mover2)

for _ in range(4):
    mover3=rebond(x_start=randint(50, 850), y_start=randint(250,750), size=25, speed=5)
    obstacle3.append(mover3)

ball_line_attack=Ball_line(y=0,number_of_balls=7,spacing=60)
ball_line_down_attack=ball_line_down(y=900,number_of_balls=7,spacing=60)
ball_sin=Ball_sin(y=900,spacing=60)
Ball_sinus_d=Ball_sin_d(y=900,spacing=60)
Ball_sinus_b=ball_sin_b(y=900,spacing=60)
Ball_sinus_h=Ball_sin_h(y=900,spacing=60)
lines_list=[]

attack = attack_select(obstacles,ball_line_attack,ball_line_down_attack, obstacles2,obstacle3,ball_sin,Ball_sinus_d, Ball_sinus_b, Ball_sinus_h,lines_list) #/!\: insert every attacks into the object :work in progress

 
font = pygame.font.SysFont("comic sans MS", 15)
boss_text = font.render("Boss HP:", True, (255, 0, 255))
boss_text_pos = (10, 40) 

font = pygame.font.SysFont("comic sans MS", 17)
player_text = font.render("HP:", True, (255, 255, 255))
player_text_pos = (10, 760)  

running = True
boss.music()
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            running = False



    player.move()

    screen.fill((0, 0, 0))
    button.draw(screen,player)
    player.draw(screen)
    barrier.draw(screen)
    boss.draw(screen)
    
    attack.select_attack(screen,player,boss)
    screen.blit(boss_text, boss_text_pos)
    screen.blit(player_text, player_text_pos)

    pygame.display.flip()
    clock.tick(FPS)
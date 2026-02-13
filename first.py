import sys
import pygame
import random
import os

file="C:\\Users\\Anubhav\\Documents\\Coding\\python\\snake-game"
os.chdir(file)

pygame.init()
pygame.mixer.init()
win=pygame.display.set_mode((600,600))
pygame.display.set_caption("Snake")

bgm = pygame.mixer.Sound("bgm.mp3")
eat = pygame.mixer.Sound("eat.mp3")
dead = pygame.mixer.Sound("duck.mp3")

bgimg = pygame.image.load('bgimg.png')
bgimg = pygame.transform.scale(bgimg,(600,600)).convert_alpha()

apple = pygame.image.load('apple.png')
apple = pygame.transform.scale(apple,(30,30)).convert_alpha()

black = (0,0,0)
red=(255,0,0)
green = (0,255,0)

clock = pygame.time.Clock()
font=pygame.font.SysFont(None,45)

def reset_game():
    return {
        "snake_x": 50,
        "snake_y": 40,
        "velocity_x": 0,
        "velocity_y": 0,
        "snk_list": [],
        "snk_length": 1,
        "score": 0,
        "food_x": random.randint(10, 550),
        "food_y": random.randint(10, 550),
        "game_over": False
    }


def text_screen(text,color,x,y):
    scree_text=font.render(text,True,color)
    win.blit(scree_text,[x,y])

def plot_snake(win,color,snk_list,snake_size):
    for x,y in snk_list:
        pygame.draw.rect(win, color, [x, y, snake_size, snake_size])

def gameloop():
    bgm.play(-1)
    state = reset_game()
    snake_x = state["snake_x"]
    snake_y = state["snake_y"]
    velocity_x = state["velocity_x"]
    velocity_y = state["velocity_y"]
    snk_list = state["snk_list"]
    snk_length = state["snk_length"]
    score = state["score"]
    food_x = state["food_x"]
    food_y = state["food_y"]
    game_over = state["game_over"]
    snake_size = 15
    fps = 60
    exit_game = False

    while not exit_game:
        if game_over:
            win.fill((168,223,142))
            text_screen("Game Over!",black,200,150)
            text_screen("Press Enter to continue!",black,130,200)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game=True
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_RETURN:
                        gameloop()
        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game=True

                if event.type==pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x=4
                        velocity_y=0
                        
                    if event.key == pygame.K_DOWN:
                        velocity_x=0
                        velocity_y=4

                    if event.key == pygame.K_UP:
                        velocity_x=0
                        velocity_y=-4
                        
                    if event.key == pygame.K_LEFT:
                        velocity_x=-4
                        velocity_y=0

            snake_x+=velocity_x
            snake_y+=velocity_y

            if abs(snake_x-food_x)<15 and abs(snake_y-food_y)<15:
                eat.play()
                score +=10
                food_x = random.randint(10,550)
                food_y = random.randint(65,550) 
                snk_length+=5

            if snake_x>600 or snake_y>600 or snake_x<0 or snake_y<0:
                pygame.mixer.stop()
                dead.play()
                game_over=True

            win.fill((168,223,142))
            text_screen("Score: " +str(score),black,5,5)
            
            win.blit(apple, (food_x, food_y))
            # pygame.draw.rect(win,red,[food_x,food_y,food_size,food_size])

            head = []
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)

            if len(snk_list)>snk_length:
                del snk_list[0]

            if head in snk_list[:-1]:
                pygame.mixer.stop()
                dead.play()
                game_over=True

            plot_snake(win, black, snk_list, snake_size)

        pygame.display.update()
        clock.tick(fps)
            

    pygame.quit()
    sys.exit()

gameloop()
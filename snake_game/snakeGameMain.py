import random
import os
import pygame
pygame.mixer.init()

pygame.init()

winWidth = 600
winHeight = 600

fps = 4

gameWindow = pygame.display.set_mode((winWidth,winHeight))
pygame.display.set_caption("Snake Game")

#colors used in game
green = (0,255,0)
red = (255,0,0)
blue = (0,0,255)
milkyWhite = (255, 255, 255, 128)
lightRed = (255,84,84)
orange = (100,65,0)
darkRed = (100,0,0)


setTime = pygame.time.Clock()

backgroundImg = pygame.image.load('D:\\Python-programs\\pygame\\imagesForGame\\snakeBg3.jpg')
fitBackgroundImg = pygame.transform.scale(backgroundImg, (winWidth, winHeight))

backgroundImg2 = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\snakeBg4.jpg")
fitBackgroundImg2 = pygame.transform.scale(backgroundImg2, (winWidth, winHeight))

thornPic = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\thornPic90.png")
thornPic90 = pygame.transform.scale(thornPic, (40, 560))

thornPic2 = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\thornPic180.png")
thornPic180 = pygame.transform.scale(thornPic2, (winWidth, 40))

appleImg = pygame.image.load("D:\\Python-programs\\pygame\\imagesForGame\\applePic.png")
fitAppleImg = pygame.transform.scale(appleImg, (40, 40))

# checking if heighScore file not exist, it creates a file named highScore and write 0 to the file.
if (not os.path.exists('D:\\Python-programs\\pygame\\snake_game\\highScore.txt')):
    with open('D:\\Python-programs\\pygame\\snake_game\\highScore.txt', 'w') as f:
        f.write('0')

with open('D:\\Python-programs\\pygame\\snake_game\\highScore.txt', 'r') as file:
        highestScore = file.read()   


def Message(size, mess, color, x_pos, y_pos):
    font = pygame.font.SysFont(None, size)
    rander = font.render(mess, True, color)
    gameWindow.blit(rander, (x_pos, y_pos))

def Message2(size, mess, color, x_pos, y_pos):
    font = pygame.font.SysFont(None, size)
    rander = font.render(mess, True, color)
    gameWindow.blit(rander, (x_pos, y_pos))
    pygame.display.update()

def Message3(size, mess, color, x_pos, y_pos):
    font = pygame.font.SysFont(None, size)
    rander = font.render(mess, True, color)
    gameWindow.blit(rander, (x_pos, y_pos))
    pygame.display.update()


def button(size, mess, color, x_pos, y_pos):
    pygame.draw.rect(gameWindow, milkyWhite, [x_pos, y_pos, 90, 30])
    Message(size, mess, color, x_pos, y_pos)
    mousePos = pygame.mouse.get_pos()
    pressedValue = pygame.mouse.get_pressed()
    if x_pos<mousePos[0]<x_pos+90 and y_pos<mousePos[1]<y_pos+30:
        pygame.draw.rect(gameWindow, blue, [x_pos, y_pos, 90, 30])
        Message(size, mess, color, x_pos, y_pos)
        if pressedValue==(1,0,0) and mess == "START":
            game_loop()
        if pressedValue==(1,0,0) and mess == "QUIT":
            pygame.quit()
            quit()
    
def intro():
    intro = False

    while intro == False:

        gameWindow.blit(fitBackgroundImg, (0,0))
        button(40, "START", red, 80, 250)
        button(40, "QUIT", red, 80, 320)
        Message2(40, f"Highest Score : {highestScore}", blue, 80, 400)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        pygame.display.update()

def food(food_x, food_y):
    # pygame.draw.rect(gameWindow, lightRed, [food_x, food_y, 40, 40]) #for rectangle block as food
    gameWindow.blit(fitAppleImg, (food_x, food_y))

def snakeBlock(x, y, snake_list, head):
    # print(snake_list)
    for x_pos,y_pos in snake_list:
        pygame.draw.rect(gameWindow, darkRed, [x_pos, y_pos, 40, 40])
    gameWindow.blit(thornPic90, (0, 40))
    gameWindow.blit(thornPic180, (0, 40))
    gameWindow.blit(thornPic90, (550, 40))
    gameWindow.blit(thornPic180, (0, 550))
    if x<40 or x+40>560 or y<80 or y+80>600:
        Message2(40, "Game Over", red, 200, 300)
        #for music after game over
        pygame.mixer.music.load("D:\\Python-programs\\pygame\\musicForGames\\game-over.mp3")
        pygame.mixer.music.play()
        setTime.tick(1)
        intro()
    if head in snake_list[:-1]:
        Message2(40, "Game Over", red, 200, 300)
        #for music after game over
        pygame.mixer.music.load("D:\\Python-programs\\pygame\\musicForGames\\game-over.mp3")
        pygame.mixer.music.play()
        setTime.tick(1)
        intro()

def score(count):
    Message2(30, f"Score : {count}", orange, 45, 8)
    if int(count)>int(highestScore):
        with open('D:\\Python-programs\\pygame\\snake_game\\highScore.txt', 'w') as file:
            file.write(str(count))

def game_loop():
    x = 40
    y = 80
    velocity_x = 40
    velocity_y = 0
    count = 0

    snake_list = []
    lenOfSnakeList = 1

    # random values
    # Create a list of numbers from 40 to 560, each differing by 40
    food_x = random.choice(list(range(40, 521, 40)))
    food_y = random.choice(list(range(80, 521, 40)))

    game_over = False

    while game_over == False:

        gameWindow.blit(fitBackgroundImg2, (0,0))

        # Event handling 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                
                if event.key == pygame.K_LEFT:
                    velocity_x = -40
                    velocity_y = 0
                if event.key == pygame.K_DOWN:
                    velocity_y = 40
                    velocity_x = 0
                if event.key == pygame.K_UP:
                    velocity_y = -40
                    velocity_x = 0
                if event.key == pygame.K_RIGHT:
                    velocity_x = 40
                    velocity_y = 0

        x = x + velocity_x
        y = y + velocity_y

        # coordinates for the head
        head = []
        head.append(x)
        head.append(y)
        # append the cordinates(x,y) of head in the snake_list
        snake_list.append(head)

        # list of coordinates of food
        coordinatesOfFoodList = []
        coordinatesOfFoodList.append(food_x)
        coordinatesOfFoodList.append(food_y)
        # print(coordinatesOfFoodList)
        # if coordinatesOfFoodList in snake_list:
        #     food_x = random.choice(list(range(40, 521, 40)))
        #     food_y = random.choice(list(range(40, 521, 40)))

        if len(snake_list)>lenOfSnakeList:
            del snake_list[0]

        # abs() function gives an absolute value
        if abs(x - food_x)<40 and abs(y - food_y)<40:
            #for music after eating the food
            pygame.mixer.music.load("D:\\Python-programs\\pygame\\musicForGames\\eating_sound.mp3")
            pygame.mixer.music.play()
            food_x = random.choice(list(range(40, 521, 40)))
            food_y = random.choice(list(range(80, 521, 40)))
            lenOfSnakeList = lenOfSnakeList + 1
            count = count + 1
        
        snakeBlock(x,y, snake_list, head)
        food(food_x, food_y)
        score(count)
        pygame.display.update()
        setTime.tick(fps)

intro()
pygame.quit()
quit()
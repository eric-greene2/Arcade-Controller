from machine import Pin, I2C
import ssd1306
import math
import time
from letters import LETTERS
import random

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

upButton = Pin(18, Pin.IN, Pin.PULL_UP)
downButton = Pin(19, Pin.IN, Pin.PULL_UP)
breakButton = Pin(10, Pin.IN, Pin.PULL_UP)

def gameSetup():
    global width, height, paddleHeight, middleHeight, ballX, ballY, playerYPos, enemyYPos, xVelocity, yVelocity, paddleSpeed, enemyPaddleSpeed, k
    width = 128
    height = 64
    paddleHeight = 15
    middleHeight = height/2
    ballX = int(width/2)
    ballY = random.randint(int(height/2)-20, int(height/2)+20)
    playerYPos = int(height/2)
    enemyYPos = int(height/2)
    xVelocity = 3
    if(random.randint(0,1)==1):
        xVelocity *= -1
    yVelocity = 2
    if(random.randint(0,1)==1):
        yVelocity *= -1
    paddleSpeed = 2
    enemyPaddleSpeed = 3
    k=0
    oled.rect(125, int(middleHeight)-int(paddleHeight/2), 2, paddleHeight, 1)
    oled.rect(3, int(middleHeight)-int(paddleHeight/2), 2, paddleHeight, 1)
    oled.show()


def drawLetter(x, y, pattern, scale=2):
    for row in range(7):
        for col in range(5):
            if pattern[row][col] == "1":
                for dx in range(scale):
                    for dy in range(scale):
                        oled.pixel(
                            x + col*scale + dx,
                            y + row*scale + dy,
                            1
                        )
def winGame():
    oled.fill(0)
    scale = 2
    start_x = 4
    y1 = 12
    y2 = 32
    spacing = 12

    x = start_x
    for c in "YOU":
        drawLetter(x, y1, LETTERS[c], scale)
        x += spacing
    
    # OVER
    x = start_x + 6
    for c in "WON":
        drawLetter(x, y2, LETTERS[c], scale)
        x += spacing

    oled.show()
    time.sleep(0.5)
    while(breakButton.value()==1 and upButton.value()==1):
        time.sleep(0.01)
    oled.fill(0)
    if(upButton.value()==0):
        gameSetup()
        playGame()
def drawGameOver():
    oled.fill(0)
    scale = 2
    start_x = 4
    y1 = 12
    y2 = 32
    spacing = 12

    x = start_x
    for c in "GAME":
        drawLetter(x, y1, LETTERS[c], scale)
        x += spacing
    
    # OVER
    x = start_x + 6
    for c in "OVER":
        drawLetter(x, y2, LETTERS[c], scale)
        x += spacing

    oled.show()
    time.sleep(0.5)
    while(breakButton.value()==1 and upButton.value()==1):
        time.sleep(0.01)
    oled.fill(0)
    if(upButton.value()==0):
        gameSetup()
        playGame()

    
def controlBall():
    global ballX, ballY, xVelocity, yVelocity, k
    if(ballX < 8 and ballX > 8+xVelocity-1 and (ballY-int(paddleHeight/2) < enemyYPos) and (ballY+int(paddleHeight/2)>enemyYPos)):
        xVelocity *= -1
    if(ballX > 122 and ballX < 122+xVelocity+1 and (ballY-int(paddleHeight/2) < playerYPos) and (ballY+int(paddleHeight/2)>playerYPos)):
        k = k+1
        if k%2==0 and k>2:
            if xVelocity>0:
                xVelocity = xVelocity+1
            elif xVelocity<0:
                xVelocity = xVelocity-1
            if yVelocity>0:
                yVelocity = yVelocity+1
            elif yVelocity<0:
                yVelocity = yVelocity-1
        xVelocity *= -1
    if(ballX < 0):
        winGame()
    if(ballY < 3 or ballY >61):
        yVelocity *= -1
        
    ballX += xVelocity
    ballY += yVelocity
    for i in range(ballX-1, ballX+2):
        for j in range(ballY-1, ballY+2):
            oled.pixel(i, j, 1)
    oled.show()
    
def controlEnemyPaddle():
    global enemyYPos, enemyPaddleSpeed
    oled.rect(3, int(enemyYPos)-int(paddleHeight/2), 2, paddleHeight, 1)
    if(ballY>enemyYPos):
        enemyYPos += enemyPaddleSpeed
    elif(ballY<enemyYPos):
        enemyYPos -= enemyPaddleSpeed

def controlPlayerPaddle():
    global paddleSpeed, playerYPos, paddleHeight
    if(upButton.value()==0):
        playerYPos += paddleSpeed
    elif(downButton.value()==0):
        playerYPos -= paddleSpeed
    if(playerYPos>64-int(paddleHeight/2)):
        playerYPos = 64-int(paddleHeight/2)
    elif(playerYPos<0+int(paddleHeight/2)):
        playerYPos = 0+int(paddleHeight/2)
    oled.rect(125, int(playerYPos)-int(paddleHeight/2), 2, paddleHeight, 1)

def wait():
    while(upButton.value()==1 and downButton.value()==1):
        time.sleep(0.01)
        
#gameSetup()

#wait()
def playGame():
    while True:
        oled.fill(0)
        controlPlayerPaddle()
        controlEnemyPaddle()
        controlBall()
        time.sleep(0.02)
        if(ballX > 128):
            drawGameOver()
        if(breakButton.value()==0):
            break

#playGame()
    
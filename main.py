from machine import Pin, I2C
import ssd1306
import math
import time
from letters import LETTERS
import pong
import arrowDodge
import DonkeyKong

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
                        

def wait():
    while(upButton.value()==1):
        time.sleep(0.01)
        
def drawGameOver():
    global flappyHighScore
    if(score>flappyHighScore):
        flappyHighScore = score
    oled.fill(0)
    oled.text('Score', 70, 10)
    oled.text(str(score), 70, 20)
    oled.text('Best:', 70, 40)
    oled.text(str(flappyHighScore), 70, 50)
    scale = 2
    start_x = 4
    y1 = 12
    y2 = 32
    spacing = 12

    # GAME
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

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

upButton = Pin(18, Pin.IN, Pin.PULL_UP)
downButton = Pin(19, Pin.IN, Pin.PULL_UP)
breakButton = Pin(10, Pin.IN, Pin.PULL_UP)

def setFlappy():
    global flappyHighScore, birdYPos, i, jumping, j, obsX, gapY, gapSize, obsWidth, speed, score
    flappyHighScore = 0
    birdYPos = 32
    i = 0
    jumping = False
    j = 0
    obsX = 127
    gapY = 24
    gapSize = 16
    obsWidth = 6
    speed = 2
    score = 0
setFlappy()

def setFlappyMap():
    global score
    oled.rect(0,0,128,2,1)
    oled.rect(0,62,128,2,1)
    oled.text(str(score), 110,10)
    
def setBird():
    for x in range(3, 6):
        for y in range(birdYPos-2, birdYPos+3):
            oled.pixel(x, y, 1)
    oled.pixel(6, birdYPos-1, 1)
    oled.pixel(6, birdYPos, 1)
    oled.pixel(6, birdYPos+1, 1)
    oled.pixel(7, birdYPos, 1)
    if(jumping):
        oled.pixel(7, birdYPos, 0)
        oled.pixel(4, birdYPos+3, 1)
    
endGame = False

def gameOver():
    global endGame
    drawGameOver()
    time.sleep(.1)
    while True:
        if(upButton.value()==0):
            playFlappyGame()
        if(breakButton.value()==0):
            oled.fill(0)
            endGame = True
            break
        
def drawObstacle():
    # Top pipe
    oled.fill_rect(obsX, 2, obsWidth, gapY - 2, 1)
    # Bottom pipe
    oled.fill_rect(
        obsX,
        gapY + gapSize,
        obsWidth,
        62 - (gapY + gapSize),
        1
    )

def moveObstacle():
    global obsX, gapY
    obsX -= speed
    if obsX < -obsWidth:
        obsX = 127
        gapY = 10 + (time.ticks_ms() % 30)  # pseudo-random gap
        
def checkCollision():
    global score
    birdX = 4  # bird occupies x = 3–7
    if obsX <= birdX <= obsX + obsWidth:
        if birdYPos < gapY or birdYPos > gapY + gapSize:
            gameOver()

def playFlappyGame():
    global birdYPos, i, j, jumping, score, speed, obsX, endGame
    wait()
    obsX = 127
    speed = 2
    score = 0
    birdYPos = 32
    i = 0
    jumping = False
    j = 0
    setFlappyMap()
    setBird()
    oled.show()

    
    while True:
        if(endGame):
            endGame = False
            break
        if obsX <= 4 <= obsX+speed-1:
            score += 1
            if(score % 3 == 0 and speed < 9):
                speed += 1
        birdYPos = birdYPos+2
        i = i+1
        oled.fill(0)
        setFlappyMap()
        if birdYPos > 61 or birdYPos < 2:
            gameOver()
        setBird()
        moveObstacle()
        drawObstacle()
        checkCollision()
        if(i==2):
            jumping = False
        if(upButton.value()==0 or downButton.value()==0):
            i = 0
            jumping = True
        if(jumping):
            birdYPos = birdYPos-4
        oled.show()
    
        time.sleep(0.01)
        j = j+1
        if(breakButton.value()==0):
            break


curSelection = 0
selectionList = ['FLAPPY BIRD', 'PONG', 'ARROW DODGE', 'DONKEY KONG']

def displayGame(curSelection):
    global selectionList
    oled.fill(0)
    word1XPos = 5
    word1YPos = 10
    word2XPos = 45
    word2YPos = 37
    scale = 3
    spacing = 17
    

    if(selectionList[curSelection].find(' ')>=0):
        for c in selectionList[curSelection][0:selectionList[curSelection].index(' ')]:
            drawLetter(word1XPos, word1YPos, LETTERS[c], scale)
            word1XPos += spacing
        for c in selectionList[curSelection][selectionList[curSelection].index(' ')+1:len(selectionList[curSelection])]:
            drawLetter(word2XPos, word2YPos, LETTERS[c], scale)
            word2XPos += spacing
    else:
        for c in selectionList[curSelection]:
            drawLetter(word1XPos, word1YPos, LETTERS[c], scale)
            word1XPos += spacing
    oled.show()
    
while True:
    while upButton.value()==1:
        displayGame(curSelection)
        if(downButton.value()==0):
            curSelection += 1
            if(curSelection>len(selectionList)-1):
                curSelection = 0
        time.sleep(0.15)
    if(curSelection == 0):
        playFlappyGame()
    if(curSelection == 1):
        pong.gameSetup()
        pong.playGame()
    if(curSelection == 2):
        arrowDodge.gameSetupArrows()
        arrowDodge.playArrows()
    if(curSelection == 3):
        DonkeyKong.setStageOne()
        stage = 7
        DonkeyKong.gameSetup()
        DonkeyKong.playDK()
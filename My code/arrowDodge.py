from machine import Pin, I2C
import ssd1306
import math
import time
import random
from letters import LETTERS

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

leftButton = Pin(18, Pin.IN, Pin.PULL_UP)
rightButton = Pin(19, Pin.IN, Pin.PULL_UP)
breakButton = Pin(10, Pin.IN, Pin.PULL_UP)
jumpButton = Pin(11, Pin.IN, Pin.PULL_UP)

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
   
highScore = 0
def gameSetupArrows():
    global highScore, characterXPos, characterYPos, jumpVelocity, touchingFloor, rightCounter, leftCounter, idlePos, height, jumpPos1, jumpPos2, fallingPos, rightPos1, rightPos2, rightPos3, leftPos1, leftPos2, leftPos3, curPos, warningIcon, leftArrow, rightArrow, downArrow, jumpCounter, jumping, cycles, score, strScore
    characterXPos = 64
    characterYPos = 64
    jumpVelocity = 0
    touchingFloor = True
    rightCounter = 0
    leftCounter = 0


    idlePos = ['001110',
           '001110',
           '001100',
           '111100',
           '011111',
           '001100',
           '001100',
           '001100',
           '001100',
           '011100',
           '010100',
           '010100']

    height = int(len(idlePos)*2)

    jumpPos1 = ['000000',
           '001110',
           '001110',
           '001100',
           '011100',
           '111110',
           '001101',
           '001100',
           '001100',
           '001100',
           '011100',
           '110110']

    jumpPos2 = ['000000',
           '000000',
           '001110',
           '001110',
           '001100',
           '011100',
           '111110',
           '001101',
           '001100',
           '001100',
           '001100',
           '011110']

    fallingPos = ['001110',
           '001110',
           '101100',
           '101101',
           '011110',
           '001100',
           '001100',
           '001100',
           '001100',
           '011100',
           '010100',
           '100010']

    rightPos1 = ['001110',
           '001110',
           '001100',
           '001100',
           '001111',
           '001100',
           '001100',
           '001100',
           '001100',
           '011100',
           '010100',
           '000110']

    rightPos2 = ['001110',
           '001110',
           '001100',
           '001100',
           '001111',
           '001110',
           '001100',
           '001100',
           '001100',
           '001100',
           '000100',
           '000100']

    rightPos3 = ['001110',
           '001110',
           '001100',
           '001100',
           '001111',
           '001110',
           '001100',
           '001100',
           '001100',
           '001100',
           '000111',
           '001100']

    leftPos1 = ['011100',
           '011100',
           '001100',
           '111100',
           '001100',
           '001100',
           '001100',
           '001100',
           '001100',
           '001110',
           '001010',
           '011000']

    leftPos2 = ['011100',
           '011100',
           '001100',
           '111100',
           '011100',
           '001100',
           '001100',
           '001100',
           '001100',
           '001100',
           '001000',
           '001000']

    leftPos3 = ['011100',
           '011100',
           '001100',
           '111100',
           '011100',
           '001100',
           '001100',
           '001100',
           '001100',
           '001100',
           '111000',
           '001100']

    warningIcon = ['11',
           '11',
           '11',
           '00',
           '00',
           '00',
           '11',
           '11']

    leftArrow =  ['001000000',
          '110000000',
          '111111111',
          '110000000',
          '001000000']

    rightArrow = ['000000100',
          '000000011',
          '111111111',
          '000000011',
          '000000100']

    downArrow = ['00100',
             '00100',
             '00100',
             '00100',
             '00100',
             '00100',
             '10101',
             '01110',
             '00100']

    curPos = idlePos
    jumpCounter = 0
    jumping = False
    cycles = 0
    score = 0
    strScore = ''

gameSetupArrows()

def drawFigure(x, y, pattern, rowNum, colNum, scale):
    for row in range(rowNum):
        for col in range(colNum):
            if pattern[row][col] == "1":
                for dx in range(scale):
                    for dy in range(scale):
                        oled.pixel(
                            x + col*scale + dx,
                            y + row*scale + dy,
                            1
                 )


class horizontalArrow:
    def __init__(self, curXPos, curYPos, speed, frequency):
        self.curXPos = curXPos
        self.curYPos = curYPos
        self.speed = speed
        self.warningTime = random.randint(30, 100)
        self.frequency = frequency
        self.arrowx1 = self.curXPos
        self.arrowx2 = self.curXPos+9
        
    
    def fireArrow(self):
        self.arrow_center_y = self.curYPos + 2
        
        charTop = (characterYPos - height)
        charBottom = characterYPos

        self.arrowx1 = self.curXPos
        self.arrowx2 = self.curXPos + 9
        self.curXPos = self.curXPos + self.speed
        if(self.speed>0):
            drawFigure(self.curXPos, self.curYPos, rightArrow, 5, 9, 1)
        else:
            drawFigure(self.curXPos, self.curYPos, leftArrow, 5, 9, 1)
        if(self.curXPos > 128 and self.speed > 0):
            self.warningTime = self.frequency
            self.curXPos = -5
        if(self.curXPos < 0 and self.speed < 0):
            self.warningTime = self.frequency
            self.curXPos = 133
        mid_left  = characterXPos + 2
        mid_right = characterXPos + 3

        y_hit = charTop <= self.arrow_center_y <= charBottom
        x_hit = mid_left <= self.arrowx2 and mid_right >= self.arrowx1

        if x_hit and y_hit:
            drawGameOver()
        
    def warnArrow(self):
        if(self.warningTime>0):
            self.warningTime -= 1
        elif(self.warningTime==0):
            self.fireArrow()
        if self.speed>0:
            if self.warningTime > 0 and self.warningTime < 20:
                drawFigure(self.curXPos+10, self.curYPos, warningIcon, 8, 2, 1)
                self.warningTime -= 1
        else:
            if self.warningTime > 0 and self.warningTime < 20:
                drawFigure(self.curXPos-10, self.curYPos, warningIcon, 8, 2, 1)
                self.warningTime -= 1
                
                

class verticalArrow:
    def __init__(self, curXPos, curYPos, speed, frequency):
        self.curXPos = random.randint(1, 127)
        self.curYPos = curYPos
        self.speed = speed
        self.warningTime = random.randint(30, 100)
        self.frequency = frequency
        self.arrowy1 = self.curYPos
        self.arrowy2 = self.curYPos+9
        
    
    def fireArrow(self):
        self.arrow_center_x = self.curXPos + 2
        
        charTop = (characterYPos - height)
        charBottom = characterYPos

        self.arrowy1 = self.curYPos
        self.arrowy2 = self.curYPos + 9
        self.curYPos = self.curYPos + self.speed
        drawFigure(self.curXPos, self.curYPos, downArrow, 9, 5, 1)
        if(self.curYPos > 64):
            self.warningTime = self.frequency
            self.curYPos = 0
            self.curXPos = random.randint(1,127)
        mid_left  = characterXPos + 2
        mid_right = characterXPos + 3

        y_hit = charTop <= self.arrowy2 and charBottom >= self.arrowy2
        x_hit = mid_left-2 <= self.arrow_center_x <= mid_right+2

        if x_hit and y_hit:
            drawGameOver()
        
    def warnArrow(self):
        if(self.warningTime>0):
            self.warningTime -= 1
        elif(self.warningTime==0):
            self.fireArrow()
        if self.warningTime > 0 and self.warningTime < 20:
            drawFigure(self.curXPos, self.curYPos+10, warningIcon, 8, 2, 1)
            self.warningTime -= 1



def drawGameOver():
    global score, highScore
    
    if score>highScore:
        highScore = score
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
    oled.text('Score', 70, 10)
    oled.text(str(score), 70, 20)
    oled.text('Best:', 70, 40)
    oled.text(str(highScore), 70, 50)

    oled.show()
    time.sleep(0.5)
    while(breakButton.value()==1 and rightButton.value()==1):
        time.sleep(0.01)
    oled.fill(0)
    if(rightButton.value()==0):
        gameSetupArrows()
        playArrows()


                        
def playArrows():
    global cycles, score, characterXPos, characterYPos, curPos, idlePos, jumpPos1, jumpPos2, touchingFloor, jumpVelocity, jumpCounter, jumping, height, rightCounter, leftCounter
    bottomRightArrow = horizontalArrow(0, 55, 3, 20)
    topLeftArrow = horizontalArrow(128, 35, -2, 30)
    downArrow = verticalArrow(50, 0, 3, 10)
    downArrow1 = verticalArrow(50, 0, 3, 10)
    downArrow2 = verticalArrow(50, 0, 3, 10)
    downArrow3 = verticalArrow(50, 0, 3, 10)
    downArrow4 = verticalArrow(50, 0, 3, 10)
    while True:
        if(breakButton.value()==0):
            break
        cycles+=1
        if cycles % 50 == 0:
            score += 1
        time.sleep(0.04)
        oled.fill(0)
        strScore = str(score)
        oled.text(strScore, 110, 10, 1)
        bottomRightArrow.warnArrow()
        topLeftArrow.warnArrow()
        downArrow.warnArrow()
        if score > 3:
            downArrow1.warnArrow()
        if score > 6:
            downArrow2.warnArrow()
        if score > 10:
            downArrow3.warnArrow()
        if score > 15:
            downArrow4.warnArrow()
        drawFigure(characterXPos, characterYPos-height, curPos, 12, 6, 2)  
        if(rightButton.value()==0 and characterXPos < 126):
            characterXPos += 1
        if(leftButton.value()==0 and characterXPos > 0):
            characterXPos -= 1
        if(jumpButton.value()==0 and touchingFloor and jumpCounter == 0):
            jumping = True
            
        if jumping == True:
            curPos = jumpPos1
            jumpCounter +=1
            if jumpCounter==2:
                curPos = jumpPos2
            if jumpCounter==3:
                jumpVelocity = 6
                curPos = idlePos
                jumpCounter = 0
                jumping = False
                touchingFloor = False
        if(jumpVelocity<2 and not touchingFloor):
            curPos = fallingPos
        if(not touchingFloor):
            jumpVelocity -= 1
        else: 
            jumpVelocity = 0
        if jumpVelocity == -6:
            jumpVelocity = 0
            touchingFloor = True
            curPos = idlePos
        
        if(not jumping and touchingFloor):
            if(rightButton.value()==0):
                if rightCounter%6==0 or rightCounter%6==1:
                    curPos = rightPos1
                if rightCounter%6==2 or rightCounter%6==3:
                    curPos = rightPos2
                if rightCounter%6==4 or rightCounter%6==5:
                    curPos = rightPos3
                rightCounter += 1
            
            elif(leftButton.value()==0):
                if leftCounter%6==0 or leftCounter%6==1:
                    curPos = leftPos1
                if leftCounter%6==2 or leftCounter%6==3:
                    curPos = leftPos2
                if leftCounter%6==4 or leftCounter%6==5:
                    curPos = leftPos3
                leftCounter += 1
            else:
                curPos = idlePos
                rightCounter = 0
                leftCounter = 0
        else:
            rightCounter = 0
            leftCounter = 0
                
            
            
        
        characterYPos = characterYPos-jumpVelocity
        oled.show()
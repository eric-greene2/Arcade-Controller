from machine import Pin, I2C
import ssd1306
import math
import time
import random
import letters

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

leftButton = Pin(18, Pin.IN, Pin.PULL_UP)
rightButton = Pin(19, Pin.IN, Pin.PULL_UP)
breakButton = Pin(10, Pin.IN, Pin.PULL_UP)
jumpButton = Pin(11, Pin.IN, Pin.PULL_UP)

def setStageOne():
    global stage
    stage = 1
setStageOne()
bestStage = 1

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
                        
    
def gameSetup():
    global downArrow, bestStage, firstBarrelS1, secondBarrelS1, stage, goalXPos, goalYPos, mapslope, ladderHeight, screenHeight, screenWidth, characterXPos, characterYPos, jumpVelocity, touchingFloor, rightCounter, leftCounter, randomLadderPlacement, iterNum, scale, idlePos, height, jumpPos1, jumpPos2, fallingPos, rightPos1, rightPos2, rightPos3, leftPos1, leftPos2, leftPos3, warningIcon, barrel1, barrel2, barrel3, barrel4, flag1, flag2, flag3, flag4, curPos, curPlatform, jumpCounter, jumping, prevChangeSlope, curChangeSlope, jumpVelocityMax, platformNum, updownCounter,currentFlagPos, scale
    mapslope = 1/16
    ladderHeight = 12
    screenHeight = 64
    screenWidth = 128
    characterXPos = 2
    characterYPos = 62
    jumpVelocity = 0
    touchingFloor = True
    rightCounter = 0
    leftCounter = 0
    randomLadderPlacement = random.randint(100,110)
    iterNum = 0
    goalXPos = 115
    goalYPos = 13

    scale = 1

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

    height = int(len(idlePos)*scale)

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

    barrel1 = ['0110',
                '1001',
                '1101',
                '0110']

    barrel2 = ['0110',
                '1001',
                '1011',
                '0110']

    barrel3 = ['0110',
                '1011',
                '1001',
                '0110']

    barrel4 = ['0110',
                '1101',
                '1001',
                '0110']

    flag1 = ['00100',
             '00100',
             '00100',
             '10101',
             '01110',
             '00000',
             '00000']

    flag2 = ['00000',
             '00100',
             '00100',
             '00100',
             '10101',
             '01110',
             '00000']

    flag3 = ['00000',
             '00000',
             '00100',
             '00100',
             '00100',
             '10101',
             '01110']

    flag4 = ['00000',
             '00100',
             '00100',
             '00100',
             '10101',
             '01110',
             '00000']
    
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
    curPlatform = 1
    jumpCounter = 0
    jumping = False
    prevChangeSlope = 0
    curChangeSlope = 0
    jumpVelocityMax = 6
    platformNum = 1
    updownCounter = 0
    currentFlagPos = 0
    barrelSetup()

def drawWin():
    oled.fill(0)
    scale = 3
    start_x = 15
    x1 = 55
    y1 = 12
    y2 = 40
    spacing = 20
    
    x = start_x

    for c in "YOU":
        drawLetter(x, y1, letters.LETTERS[c], scale)
        x += spacing
    
    # OVER
    x = start_x + 6
    for c in "WIN":
        drawLetter(x1, y2, letters.LETTERS[c], scale)
        x1 += spacing
    oled.show()
    time.sleep(0.5)
    while(breakButton.value()==1 and rightButton.value()==1):
        time.sleep(0.01)
    oled.fill(0)
        
def drawGameOver():
    global stage, bestStage
    
    if stage>bestStage:
        bestStage = stage
    oled.fill(0)
    scale = 2
    start_x = 4
    y1 = 12
    y2 = 32
    spacing = 12

    x = start_x
    for c in "GAME":
        drawLetter(x, y1, letters.LETTERS[c], scale)
        x += spacing
    
    # OVER
    x = start_x + 6
    for c in "OVER":
        drawLetter(x, y2, letters.LETTERS[c], scale)
        x += spacing
        
    oled.text('Stage', 70, 10)
    oled.text(str(stage), 70, 20)
    oled.text('Best:', 70, 40)
    oled.text(str(bestStage), 70, 50)

    oled.show()
    time.sleep(0.5)
    while(breakButton.value()==1 and rightButton.value()==1):
        time.sleep(0.01)
    oled.fill(0)
    if(rightButton.value()==0):
        gameSetup()
        playDK()
    oled.show()
    
    
scale = 1
def drawFigure(x, y, pattern, rowNum, colNum, scale=scale):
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



class barrel:
    def __init__(self, curXPos, curYPos, speed, delay, scale, platformNum, drop):
        self.drop = drop
        self.curXPos = curXPos
        self.curYPos = curYPos
        self.speed = speed
        self.scale = scale
        self.baseWidth = 4
        self.baseHeight = 4
        self.warningTime = random.randint(30, 100)
        self.delay = delay
        self.barrelx1 = self.curXPos
        self.barrelx2 = self.curXPos+self.baseWidth*self.scale
        self.barrelTop = self.curYPos-self.baseHeight*self.scale
        self.curDisplay = 1
        self.roundsPassed = 0
        self.platformNum = platformNum
        self.curChangeSlopeBarrel = int(self.curXPos*mapslope)
        self.prevChangeSlope = self.curChangeSlopeBarrel
        self.OGXPos = self.curXPos
        self.OGYPos = self.curYPos
        self.waitTime = self.delay
        self.OGPlatform = self.platformNum
        self.falling = False
        self.platformDrop = 0
        
    def reset(self):
        self.waitTime -= 1
        if(self.waitTime<=0):
            self.curXPos = self.OGXPos
            self.curYPos = self.OGYPos
            self.platformNum = self.OGPlatform
            self.waitTime = self.delay
            
    def launchBarrel(self):
        if(self.waitTime!=0):
            self.waitTime -= 1
        else:
            charTop = (characterYPos - height)
            charBottom = characterYPos
            self.barrelx1 = self.curXPos
            self.barrelx2 = self.curXPos+self.baseWidth*self.scale
            self.barrelTop = self.curYPos-self.baseHeight-1-self.baseHeight*self.scale
            
            if(self.falling and self.platformDrop > 0):
                if(self.platformNum%2 == 1):
                    self.curXPos += 1
                else:
                    self.curXPos -= 1
                self.curYPos += 1
                self.platformDrop -= 1
                if(self.platformDrop == 0):
                    self.falling = False
            if(self.curDisplay%4 == 0):
                drawFigure(self.curXPos, self.curYPos, barrel1, self.baseHeight, self.baseWidth, self.scale)
            if(self.curDisplay%4 == 1):
                drawFigure(self.curXPos, self.curYPos, barrel2, self.baseHeight, self.baseWidth, self.scale)
            if(self.curDisplay%4 == 2):
                drawFigure(self.curXPos, self.curYPos, barrel3, self.baseHeight, self.baseWidth, self.scale)
            if(self.curDisplay%4 == 3):
                drawFigure(self.curXPos, self.curYPos, barrel4, self.baseHeight, self.baseWidth, self.scale)
            if self.roundsPassed%3==0:
                self.curDisplay += 1
            self.roundsPassed += 1
            
            if self.platformNum %2 == 1:
                if(not self.falling):
                    self.curXPos = self.curXPos - self.speed
                self.curChangeSlopeBarrel = int(self.curXPos*mapslope)
                if(self.curChangeSlopeBarrel<self.prevChangeSlope):
                    self.curYPos += 1
            else:
                if(not self.falling):
                    self.curXPos = self.curXPos + self.speed
                self.curChangeSlopeBarrel = int(self.curXPos*mapslope)
                if(self.curChangeSlopeBarrel>self.prevChangeSlope):
                    self.curYPos += 1
            self.prevChangeSlope = int(self.curXPos*mapslope)
            
            if(self.drop == True):
                if(self.curXPos-self.speed <= 135-randomLadderPlacement <= self.curXPos and self.platformNum == 3):
                    self.platformNum -= 1
                    self.falling = True
                    self.platformDrop = ladderHeight-1
                    #self.curYPos += ladderHeight-1
                if(self.curXPos-self.speed <= randomLadderPlacement <= self.curXPos and self.platformNum == 2):
                    self.platformNum -= 1
                    self.falling = True
                    self.platformDrop = ladderHeight+2
                    #self.curYPos += (ladderHeight+3)
            y_hit = charBottom-height >= self.barrelTop
            x_hit = self.curXPos < characterXPos < self.barrelx2-1
            self.samePlatform = self.platformNum == platformNum
            
            if(self.curXPos < 0 or self.curXPos > 128):
                self.reset()

            if x_hit and y_hit and self.samePlatform:
                drawGameOver()

class verticalArrow:
    def __init__(self, curXPos, curYPos, speed, frequency, warningTime):
        self.curXPos = curXPos
        self.curYPos = curYPos
        self.speed = speed
        self.warningTime = warningTime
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

def playDK():
    global firstBarrelS7, secondBarrelS7, firstArrowS7, secondArrowS7, thirdArrowS7, fourthArrowS7, seventhArrowS7, eighthArrowS7, ninthArrowS7, tenthArrowS7, eleventhArrowS7, thirteenthArrowS7, forteenthArrowS7, fifteenthArrowS7, sixteenthArrowS7, firstBarrelS6, secondBarrelS6, thirdBarrelS6, fourthBarrelS6, firstArrowS6, secondArrowS6, thirdArrowS6, fourthArrowS6, firstBarrelS5, secondBarrelS5, thirdBarrelS5, fourthBarrelS5, fifthBarrelS5, sixthBarrelS5, secondBarrelS4, firstBarrelS4, firstArrowS4, secondArrowS4, thirdArrowS4, fourthArrowS4, fifthArrowS4, sixthArrowS4, seventhArrowS4, eighthArrowS4, ninthArrowS4, tenthArrowS4, eleventhArrowS4, twelfthArrowS4, thirteenthArrowS4, forteenthArrowS4, secondArrowS3, thirdArrowS3, firstBarrelS3, downArrow, firstArrowS3, firstBarrelS2, secondBarrelS2, thirdBarrelS2, fourthBarrelS2, firstBarrelS1, secondBarrelS1, currentFlagPos, stage, iterNum, flag1, flag2, flag3, flag4, barrel1, barrel2, barrel3, barrel4, updownCounter, platformNum, jumpVelocityMax, prevChangeSlope, curChangeSlope, curPlatform, characterXPos, characterYPos, curPos, idlePos, jumpPos1, jumpPos2, touchingFloor, jumpVelocity, jumpCounter, jumping, height, rightCounter, leftCounter
    while True:
        if(breakButton.value()==0):
            break
        iterNum += 1
        if(updownCounter != 0):
            updownCounter -= 1
        curChangeSlope = int(characterXPos*mapslope)
        if platformNum %2 == 1:
            if(curChangeSlope>prevChangeSlope):
                characterYPos -= 1
            if(curChangeSlope<prevChangeSlope):
                characterYPos += 1
        else:
            if(curChangeSlope>prevChangeSlope):
                characterYPos += 1
            if(curChangeSlope<prevChangeSlope):
                characterYPos -= 1
        prevChangeSlope = int(characterXPos*mapslope)
        oled.fill(0)
        oled.text("Stage", 0, 2, 1)
        oled.text(str(stage), 44, 2, 1)
        mapSetup()
        
        if(stage==1):
            firstBarrelS1.launchBarrel()
            secondBarrelS1.launchBarrel()
        if(stage==2):
            firstBarrelS2.launchBarrel()
            secondBarrelS2.launchBarrel()
            thirdBarrelS2.launchBarrel()
            fourthBarrelS2.launchBarrel()
        if(stage==3):
            firstArrowS3.warnArrow()
            firstBarrelS3.launchBarrel()
            secondArrowS3.warnArrow()
            thirdArrowS3.warnArrow()
        if(stage==4):
            firstArrowS4.warnArrow()
            secondArrowS4.warnArrow()
            thirdArrowS4.warnArrow()
            fourthArrowS4.warnArrow()
            fifthArrowS4.warnArrow()
            sixthArrowS4.warnArrow()
            seventhArrowS4.warnArrow()
            eighthArrowS4.warnArrow()
            ninthArrowS4.warnArrow()
            tenthArrowS4.warnArrow()
            eleventhArrowS4.warnArrow()
            twelfthArrowS4.warnArrow()
            thirteenthArrowS4.warnArrow()
            forteenthArrowS4.warnArrow()
            firstBarrelS4.launchBarrel()
            secondBarrelS4.launchBarrel()
        if(stage==5):
            firstBarrelS5.launchBarrel()
            secondBarrelS5.launchBarrel()
            thirdBarrelS5.launchBarrel()
            fourthBarrelS5.launchBarrel()
            fifthBarrelS5.launchBarrel()
            sixthBarrelS5.launchBarrel()
        if(stage==6):
            firstBarrelS6.launchBarrel()
            secondBarrelS6.launchBarrel()
            thirdBarrelS6.launchBarrel()
            fourthBarrelS6.launchBarrel()
            firstArrowS6.warnArrow()
            secondArrowS6.warnArrow()
            thirdArrowS6.warnArrow()
            fourthArrowS6.warnArrow()
        if(stage==7):
            firstBarrelS7.launchBarrel()
            secondBarrelS7.launchBarrel()
            firstArrowS7.warnArrow()
            secondArrowS7.warnArrow()
            thirdArrowS7.warnArrow()
            fourthArrowS7.warnArrow()
            seventhArrowS7.warnArrow()
            eighthArrowS7.warnArrow()
            ninthArrowS7.warnArrow()
            tenthArrowS7.warnArrow()
            eleventhArrowS7.warnArrow()
            thirteenthArrowS7.warnArrow()
            forteenthArrowS7.warnArrow()
            fifteenthArrowS7.warnArrow()
            sixteenthArrowS7.warnArrow()
        if(stage==8):
            drawWin()
            
        drawFigure(characterXPos, characterYPos-height+1, curPos, 12, 6)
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
                jumpVelocity = jumpVelocityMax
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
        if jumpVelocity == -1*jumpVelocityMax:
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
                
        if((updownCounter == 0) and (platformNum == 1) and (characterXPos-5 <= randomLadderPlacement <= characterXPos+2) and jumpButton.value()==0 and touchingFloor):
            characterYPos -= ladderHeight+3
            platformNum = 2
            updownCounter = 10
        if((updownCounter == 0) and (platformNum == 2) and (characterXPos+2 >= 128-randomLadderPlacement >= characterXPos-5) and jumpButton.value()==0 and touchingFloor):
            characterYPos -= ladderHeight-1
            platformNum = 3
            updownCounter = 10
        if((updownCounter == 0) and (platformNum == 2) and (characterXPos-5 <= randomLadderPlacement <= characterXPos+2) and jumpButton.value()==0 and touchingFloor):
            characterYPos += ladderHeight+3
            platformNum = 1
            updownCounter = 10
        if((updownCounter == 0) and (platformNum == 3) and (characterXPos+2 >= 128-randomLadderPlacement >= characterXPos-5) and jumpButton.value()==0 and touchingFloor):
            characterYPos += ladderHeight-1
            platformNum = 2
            updownCounter = 10
            
        if(iterNum%4==0):
            currentFlagPos += 1
        if(currentFlagPos%4==0):
            drawFigure(goalXPos, goalYPos, flag1, 7, 5, scale=1)
        elif(currentFlagPos%4==1):
            drawFigure(goalXPos, goalYPos, flag2, 7, 5, scale=1)
        elif(currentFlagPos%4==2):
            drawFigure(goalXPos, goalYPos, flag3, 7, 5, scale=1)
        elif(currentFlagPos%4==3):
            drawFigure(goalXPos, goalYPos, flag4, 7, 5, scale=1)
        if(characterXPos == goalXPos and platformNum == 3):
            stage += 1
            gameSetup()
        characterYPos = characterYPos - jumpVelocity
        oled.show()
        



def drawLadder(xpos, ypos, height, width):
    for y in range(ypos-height, ypos):   
        oled.pixel(xpos, y, 1)
        if (y%5==0):
            oled.hline(xpos, y, width, 1)          
    y = ypos
    for y in range(ypos-height, ypos):
        oled.pixel(xpos+width, y, 1)
    
def mapSetup():
    global ladderHeight, randomLadderPlacement, screenWidth, screenHeight
    for x in range(0, screenWidth):
        oled.pixel(x, int(screenHeight-x*mapslope), 1)
        if(x==randomLadderPlacement):
            drawLadder(x, screenHeight-int(x*mapslope), ladderHeight+3, 10)
        oled.pixel(x, int(screenHeight-ladderHeight+x*mapslope-2*screenWidth*mapslope), 1)
        if(x==screenWidth-randomLadderPlacement):
            drawLadder(x, int(screenHeight-ladderHeight+x*mapslope-2*screenWidth*mapslope), ladderHeight-1, 10)
        oled.pixel(x, int(screenHeight-x*mapslope - ladderHeight - 3*screenWidth*mapslope), 1)

def barrelSetup(): # ADD NEW BARRELS
    global firstBarrelS7, secondBarrelS7, firstArrowS7, secondArrowS7, thirdArrowS7, fourthArrowS7, seventhArrowS7, eighthArrowS7, ninthArrowS7, tenthArrowS7, eleventhArrowS7, thirteenthArrowS7, forteenthArrowS7, fifteenthArrowS7, sixteenthArrowS7, firstBarrelS6, secondBarrelS6, thirdBarrelS6, fourthBarrelS6, firstArrowS6, secondArrowS6, thirdArrowS6, fourthArrowS6, firstBarrelS5, secondBarrelS5, thirdBarrelS5, fourthBarrelS5, fifthBarrelS5, sixthBarrelS5, secondBarrelS4, firstBarrelS4, firstArrowS4, secondArrowS4, thirdArrowS4, fourthArrowS4, fifthArrowS4, sixthArrowS4, seventhArrowS4, eighthArrowS4, ninthArrowS4, tenthArrowS4, eleventhArrowS4, twelfthArrowS4, thirteenthArrowS4, forteenthArrowS4, secondArrowS3, thirdArrowS3, firstBarrelS1, secondBarrelS1, firstBarrelS2, secondBarrelS2, thirdBarrelS2, fourthBarrelS2, firstArrowS3, firstBarrelS3
    
    #First
    firstBarrelS1 = barrel(120, 12, 3, 30, 2, 3, True)
    secondBarrelS1 = barrel(0, 28, 1, 50, 2, 2, False)
    
    #Second
    firstBarrelS2 = barrel(120, 12, 1, 10, 2, 3, True)
    secondBarrelS2 = barrel(50, 56, 0, 0, 1, 1, False)
    thirdBarrelS2 = barrel(120, 12, 1, 10, 2, 3, False)
    fourthBarrelS2 = barrel(0, 32, 1, 20, 1, 2, True)
    
    #Third
    firstArrowS3 = verticalArrow(50, 0, 3, 10, 30)
    secondArrowS3 = verticalArrow(128-randomLadderPlacement+2, 0, 3, 10, 70)
    thirdArrowS3 = verticalArrow(randomLadderPlacement-3, 0, 2, 10, 70)
    firstBarrelS3 = barrel(50, 56, 0, 0, 1, 1, False)
    
    #Fourth
    firstArrowS4 = verticalArrow(5, 0, 3, 100, 10)
    secondArrowS4 = verticalArrow(10, 0, 3, 100, 15)
    thirdArrowS4 = verticalArrow(15, 0, 3, 100, 20)
    fourthArrowS4 = verticalArrow(20, 0, 3, 100, 25)
    fifthArrowS4 = verticalArrow(25, 0, 3, 100, 30)
    sixthArrowS4 = verticalArrow(30, 0, 3, 100, 35)
    seventhArrowS4 = verticalArrow(50, 0, 3, 100, 40)
    eighthArrowS4 = verticalArrow(55, 0, 3, 100, 45)
    ninthArrowS4 = verticalArrow(60, 0, 3, 100, 50)
    tenthArrowS4 = verticalArrow(65, 0, 3, 100, 55)
    eleventhArrowS4 = verticalArrow(70, 0, 3, 100, 60)
    twelfthArrowS4 = verticalArrow(75, 0, 3, 100, 65)
    thirteenthArrowS4 = verticalArrow(80, 0, 3, 100, 70)
    forteenthArrowS4 = verticalArrow(85, 0, 3, 100, 75)
    firstBarrelS4 = barrel(0, 20, 1, 50, 4, 2, True)
    secondBarrelS4 = barrel(120, 12, 4, 50, 2, 3, True)
    
    #Fifth
    firstBarrelS5 = barrel(120, 12, 2, 50, 2, 3, True)
    secondBarrelS5 = barrel(120, 12, 2, 70, 2, 3, True)
    thirdBarrelS5 = barrel(120, 12, 2, 90, 2, 3, True)
    fourthBarrelS5 = barrel(120, 12, 2, 110, 2, 3, True)
    fifthBarrelS5 = barrel(120, 12, 2, 130, 2, 3, True)
    sixthBarrelS5 = barrel(120, 12, 2, 150, 2, 3, True)
    
    #Sixth
    firstBarrelS6 = barrel(120, 16, 2, 50, 1, 3, True)
    secondBarrelS6 = barrel(120, 52, 2, 50, 1, 1, True)
    thirdBarrelS6 = barrel(50, 56, 0, 0, 1, 1, False)
    fourthBarrelS6 = barrel(0, 28, 3, 50, 2, 2, True)
    firstArrowS6 = verticalArrow(128-randomLadderPlacement+2, 0, 3, 30, 70)
    secondArrowS6 = verticalArrow(randomLadderPlacement-3, 0, 2, 30, 70)
    thirdArrowS6 = verticalArrow(50, 0, 3, 10, 30)
    fourthArrowS6 = verticalArrow(75, 0, 2, 10, 30)
    
    #Seventh
    firstBarrelS7 = barrel(120, 12, 3, 30, 2, 3, True)
    secondBarrelS7 = barrel(0, 28, 1, 50, 2, 2, False)
    firstArrowS7 = verticalArrow(10, 0, 3, 20, 0)
    secondArrowS7 = verticalArrow(15, 0, 3, 20, 0)
    thirdArrowS7 = verticalArrow(20, 0, 3, 20, 0)
    fourthArrowS7 = verticalArrow(25, 0, 3, 20, 0)
    seventhArrowS7 = verticalArrow(55, 0, 3, 20, 0)
    eighthArrowS7 = verticalArrow(60, 0, 3, 20, 0)
    ninthArrowS7 = verticalArrow(65, 0, 3, 20, 0)
    tenthArrowS7 = verticalArrow(75, 0, 3, 20, 0)
    eleventhArrowS7 = verticalArrow(120, 0, 3, 20, 0)
    thirteenthArrowS7 = verticalArrow(95, 0, 3, 20, 0)
    forteenthArrowS7 = verticalArrow(100, 0, 3, 20, 0)
    fifteenthArrowS7 = verticalArrow(105, 0, 3, 20, 0)
    sixteenthArrowS7 = verticalArrow(110, 0, 3, 20, 0)
     
    
#gameSetup()
#playDK()


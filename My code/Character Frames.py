from machine import Pin, I2C
import ssd1306
import math
import time
import random

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

leftButton = Pin(18, Pin.IN, Pin.PULL_UP)
rightButton = Pin(19, Pin.IN, Pin.PULL_UP)
breakButton = Pin(10, Pin.IN, Pin.PULL_UP)
jumpButton = Pin(11, Pin.IN, Pin.PULL_UP)

characterXPos = 2
characterYPos = 64
mapslope = -1/10
jumpVelocity = 0
touchingFloor = True
rightCounter = 0
leftCounter = 0

scale = 2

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





curPos = idlePos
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
jumpCounter = 0
jumping = False
def playDK():
    global characterXPos, characterYPos, curPos, idlePos, jumpPos1, jumpPos2, touchingFloor, jumpVelocity, jumpCounter, jumping, height, rightCounter, leftCounter
    while True:
        
        time.sleep(0.04)
        oled.fill(0)
        drawFigure(characterXPos, characterYPos-height, curPos, 12, 6)  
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
        
playDK()
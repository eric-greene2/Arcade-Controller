from microAlgebraClass import Algebra
from microExtraCalcFunctions import findCurP, parenthesisBreakdown
from machine import Pin, I2C
import ssd1306
import math
import time


def solve(y1):

    y1.createList()
    parenthesisBreakdown(y1.manipulateList, y1.pList)
    y1.manipulateList
    if(len(y1.pList)==0):
        y1.pemdasHelper(y1.manipulateList)
    y1.manipulateList


    while('(' in y1.manipulateList):
        y1.pList = []
        parenthesisBreakdown(y1.temp, y1.pList)
        curSection = findCurP(y1.pList)
        y1.temp = y1.manipulateList.copy()
        parenthesisBreakdown(y1.temp, y1.pList)
        curSection = findCurP(y1.pList)
        y1.temp[curSection[0]+1:curSection[1]]
        #print(y1.pemdasHelper())
        curSection = findCurP(y1.pList)
        curSection[0], curSection[1]
        y1.temp[curSection[0]+1:curSection[1]]
        y1.basicSolve(y1.temp[curSection[0]+1:curSection[1]])
        y1.temp[curSection[0]+1:curSection[1]]
        part = y1.pemdasHelper(y1.temp[curSection[0]+1:curSection[1]])
        y1.temp.insert(curSection[0], y1.basicSolve(part))
        curSection = findCurP(y1.pList)
        for elements in y1.temp[curSection[0]:curSection[1]+1]:
            y1.temp.pop(curSection[0]+1)
        y1.manipulateList = y1.temp

    y1.pemdasHelper(y1.manipulateList)
    return y1.basicSolve(y1.manipulateList)
    
#curLocation = findCurP(y1.pList)





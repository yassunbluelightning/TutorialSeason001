#s04timerTest.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason001")
lse.errToFile()
####
tk.updateMainLabel("This shows How to Use Timer.")
global count
global outStr
count = 0
outStr = ""
####
def initGame() :
  global count
  global outStr
  count = 0
  outStr = ""
  tk.startTimerFunctionAfter(
"TutorialSeason001:s04timerTest.gameLoop", 0.1)
####
def gameLoop():
  global count
  global outStr
  count +=  1
  outStr += f"{count:02}"
  tk.title(outStr)
  if count >= 100:
    tk.stopTkTimer()
    tk.appendTitleLabel("\nto ReStart, touch 'Four'.")
####
def button(eventNum) :
  if eventNum == 4 :
    initGame()
tk.startTimerFunctionAfter("TutorialSeason001:s04timerTest.gameLoop", 0.1)

tk.bindButtonFunction("TutorialSeason001:s04timerTest.button")

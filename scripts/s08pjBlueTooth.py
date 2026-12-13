###s08pjBlueTooth.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason001")
lse.errToFile()
####
import pjBlueTooth as bt
####
try :
  from pjBlueToothClass import pjBlueToothClass
except ModuleNotFoundError as e :
  lse.printExc(e)
  lse.print("BlueTooth has some of Problems; Once End this App, and then ReStart this App Again.")
except NameError as e :
  lse.printExc(e)
  lse.print("BlueTooth has some of Problems; Once End this App, and then ReStart this App Again.")
####
btObj = pjBlueToothClass()
####
tk.bindKeyPressFunction("TutorialSeason001:s08pjBlueTooth.btObj.keyPress")

tk.bindButtonFunction("TutorialSeason001:s08pjBlueTooth.btObj.clickFirst")

bt.bindPeripheralMgrDidReceiveWrite("TutorialSeason001:s08pjBlueTooth.btObj.peripheralMgrDidReceiveWrite")

bt.bindOpponentDeviceNamesUpdated("TutorialSeason001:s08pjBlueTooth.btObj.opponentDeviceNamesUpdated")

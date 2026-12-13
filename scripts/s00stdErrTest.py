#s00stdErrTest.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason001")
lse.errToFile()
###
tk.stopTkTimer() ####Avoid influence from the OtherApp Which Uses Timer in the Same Project;YassunAdd;2025-1001;;
####tk.setMainLabelFontSize(18)
####tk.setTitleLabelFontSize(18)
tk.updateMainLabel("Now You Can Get Error Message in Two Ways.\n" + "**1of2; Back to 'Edit Script' window, and Touch 'Show logStdError' at BottomRight.\n")
####+ "**2of3; Back to 'DirectoryView', \n" + "and Open 'logFiles/logStdErr.txt'.\n" )
tk.title( "**2of2; Catch Exception 'e', and call 'lse.printExc(e)', then you Can Get it like Below.\n"  )
###
try :
  a = 1 + "2"
  pass
except Exception as e :
  lse.printExc(e)
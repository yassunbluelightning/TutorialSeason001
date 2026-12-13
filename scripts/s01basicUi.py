#s01basicUI.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason001")
lse.errToFile()
####
tk.stopTkTimer() ####Avoid influence from the OtherApp Which Uses Timer in the Same Project;YassunAdd;2025-1001;;
tk.updateMainLabel("s01basicUI")
tk.title("This shows some of Basic UI.")
tk.createRectangle("rect1",
100,32, 1.0,
200,200,65000,
255,255,0,255)
tk.setPosition("rect1",
100.0,100.0)


tk.createPolygon("poly1",
"50,10,90,10,90,50,50,50,50,10",
1.0,
200.0,200.0,65000,
0,255,0,255)
tk.setPosition("poly1",
50.0,400.0)

tk.createCircle("cir1",
16.0,1.0,
200.0,200.0,65000,
255,0,0,255)
tk.setPosition("cir1",
50.0,200.0)

tk.createLabel("lbl1",
1.0,
200.0,200.0,65000,
21,0,255,255,255)
tk.setPosition("lbl1",
50.0,225.0)
tk.setText("lbl1","Hello, Label Text.")
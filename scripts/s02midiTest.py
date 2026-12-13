#s02midiTest.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason001")
lse.errToFile()
####
tk.stopTkTimer() ####Avoid influence from the OtherApp Which Uses Timer in the Same Project;YassunAdd;2025-1001;;
tk.updateMainLabel("s02midiTest\n" + "(Syntax): sound.midi(channnelNumber,noteNumber,noteLength)")
tk.title("This plays some of MIDI notes.")
sound.midi(0,54,3.0)
sound.midi(1,64,2.0)
sound.midi(2,71,1.0)
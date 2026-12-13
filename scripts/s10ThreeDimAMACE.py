#s10ThreeDimAMACE.py
#### We wanted users to "ONLY SEE Python codes" such as 'pjAMACEcameraAngle.py".
#### But in order to Pass Through "Apple GuideLine2.2-BetaTesting",
#### We needed to Hide "ONLY SEE Python codes" function.
#### 'cause it is regarded as "incomplete features that users areNot required to use"
#### in "Apple GuideLine2.2-BetaTesting".
#### We love Steve Jobs.
#### Steve Jobs Says "Real Artists Ship" or "Real Artist Ships".
#### So we go forward in order to Pass Through it and in order to Ship this app.
#### But You Can See and Please See the Python codes such as 'pjAMACEcameraAngle.py" 
#### in the other apps such as "PeterJohnThreeDim", "PeterJohnNumPyV4",
#### "PeterJohnNumPyMatplotlib" and "PeterJohnPyTorch".
#### "AMACE", which stands for "All Men Are Created Equal",
#### is a member product of "PeterJohn" family
#### though the name "AMACE" doesNot include the name "PeterJohn".
#### It is the same as that "Dino" is a member product of "Ferrari" family 
#### though the name "Dino" doesNot include the name "Ferrari".
#### Anyway, You Can "ONLY SEE" a Python code of "s10ThreeDimAMACE.py".
#### Enjoy Playing the Game "AMACE" after it is Shipped.
import pj
import pjTkInter as tk
import pjThreeDim as pj3d
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.errToFile()
lse.setProjectName("TutorialSeason001")
####
tk.updateMainLabel("AMACE, All Men Are Created Equal.")
tk.title("AMACE, All Men Are Created Equal.")
tk.removeAllFromCanvas()
####
import os
import shutil
import math
import random
####
##mateFileName="Material.001 Base Color_YassunThreeDim2025-0427-1717PM.png"
##daeFileName="2025-0427-2022PM(Sun)YassunThreeDim_CenterLineSelectNKeyItemMedianXzero_ObjectModeMirrorApply_ObjectModeNKeyItemTransformDimensions_TransformPivotPointBBcenter_CollectionCameraAndLightRemovedByX_BBsizeByEditModeScale_SetOriginOriginTo3dCursori.dae"
##mateFileName="max_diffuse.png"
##daeFileName="max.dae"
####
def create3dModel(mateFileName,daeFileName,meshName,modelName) :
  srcAbsPath1=lse.bundleAppPath + \
    "/PeterJohn.scnassets/"+mateFileName
  ##destAbsPath1=lse.sandBoxProjDirPath + \
  ##"/images/"+mateFileName
  ##if os.path.isfile( srcAbsPath1 ) and not os.path.isfile( destAbsPath1 ):
  ##  shutil.copy2( srcAbsPath1, destAbsPath1 )
  srcAbsPath2=lse.bundleAppPath + \
    "/PeterJohn.scnassets/"+daeFileName
  ##destAbsPath2=lse.sandBoxProjDirPath + \
  ##  "/images/"+daeFileName
  ##if os.path.isfile( srcAbsPath2 ) and not os.path.isfile( destAbsPath2 ):
  ##  shutil.copy2( srcAbsPath2, destAbsPath2 )
  ##if os.path.isfile( destAbsPath1 ) and os.path.isfile( destAbsPath2 ) :
  if os.path.isfile( srcAbsPath1 ) and os.path.isfile( srcAbsPath2 ) :
    pj3d.createSCNSceneWithFilePath(
      srcAbsPath2,
      meshName,
      modelName,0,0,0 )
  mi1,mi2,mi3,ma1,ma2,ma3 = pj3d.getBoundingBoxMinMax(modelName)
  ##lse.print(f"min;{mi1,mi2,mi3},\nmax;{ma1,ma2,ma3}")
  width = ma1 - mi1
  height = ma2 - mi2
  depth = ma3 - mi3
  ##lse.print(f"height;{height}")
  if height == 0 : ##Avoid DivisionByZero;Line65;
    height = 1
  ####
  pj3d.setScale(modelName,1/height,1/height,1/height)
####
##create3dModel(mateFileName,daeFileName,
##  "Cube","fox")
#### set Fox Position;;
####pj3d.setPosition("fox",5.0,0.5,34)
#### set Camera Position;;
pj3d.setCameraConstraintLookAt("camera", "fox")
pj3d.setPosition("camera",4.5,0.53,36) ##
####
pj3d.createFloor("floor",
   0,-0.01,0, ## 'y' Needs Minus Value;
   0,255,0,123) ##Green;Alpha255;
####
pj3d.setPhysicsBodyStatic("fox",1,4,0)##Static(catergory,contactTest,collision);
####
pj3d.setPhysicsBodyStatic("floor",2,0,0)##Static(catergory,contactTest,collision);
#### Light;;
pj3d.setPosition("omniLight",0,4,0)##MakeGreenFloor;
pj3d.setLightIntensity("omniLight",4000)##MakeGreenFloor;
####
pj3d.setPosition("ambientLight",0,-2,0)
pj3d.setLightIntensity("ambientLight",3000)##MakeGreenFloor;
pj3d.setColor("ambientLight",192,77,0,255) ##Yellow
####
pj.changeTitleLabelToReplMode()
sound.setTouchesEndedOn() ##
tk.setTitleLabelBgColor(1,2,3,0) ##
pj3d.changePortRaitGamePadToThreeDimMode() ##set PortRaitGamePad To ThreeDim;;
####
from pjAMACEcameraAngle import pjAMACEcameraAngleClass
ca = pjAMACEcameraAngleClass()
tk.bindKeyPressFunction("TutorialSeason001:s10ThreeDimAMACE.ca.keyPress")

tk.bindButtonFunction("TutorialSeason001:s10ThreeDimAMACE.ca.button")

tk.bindMotionFunction("TutorialSeason001:s10ThreeDimAMACE.ca.motion")

tk.bindMotionRightFunction("TutorialSeason001:s10ThreeDimAMACE.ca.motionRight")

tk.bindMotionCanvasFunction("TutorialSeason001:s10ThreeDimAMACE.ca.motionCanvas")

tk.startTimerFunctionAfter("TutorialSeason001:s10ThreeDimAMACE.ca.gameLoop", ca.speed)

pj3d.bindContactFunction("TutorialSeason001:s10ThreeDimAMACE.ca.contact")

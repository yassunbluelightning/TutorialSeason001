#pjAMACEcameraAngle.py
import pj
import pjThreeDim as pj3d
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason001")
lse.errToFile()
####
import os
import math
import random
class pjAMACEcameraAngleClass :
  ####
  def __init__(self) :
    self.initGame()
  ####
  def create3dModel(self,mateFileName,daeFileName,meshName,modelName) :
    srcAbsPath1=lse.bundleAppPath + \
    "/PeterJohn.scnassets/"+mateFileName
    srcAbsPath2=lse.bundleAppPath + \
    "/PeterJohn.scnassets/"+daeFileName
    if not os.path.isfile( srcAbsPath1 ) :
      lse.print(f"doesNot Exist;{srcAbsPath1}")
      return
    if not os.path.isfile( srcAbsPath2 ) :
      lse.print(f"doesNot Exist;{srcAbsPath2}")
      return
    if os.path.isfile( srcAbsPath1 ) and os.path.isfile( srcAbsPath2 ) :
      pj3d.createSCNSceneWithFilePath(
        srcAbsPath2,
        meshName,
        modelName,0,0,0 )
    ####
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
  def putArmyAt(self,x,z) :
    self.create3dModel(self.mateList[2],self.daeList[2],
    "Mesh_0","army")
    pj3d.setPosition("army", 
    x * 3 + 1.5, 0.5, z * 3 + 1.5 )
  ####
  def putEmperorAt(self,x,z) :
    self.create3dModel(self.mateList[4],self.daeList[4],
    "Mesh_0","emperor")
    pj3d.setPosition("emperor", 
    x * 3 + 1.5, 0.5, z * 3 + 1.5 )
  ####
  def putEnemyAt(self,enemyName,x,z) :
    if enemyName == "army" :
      self.putArmyAt(x,z)
    elif enemyName == "emperor" :
      self.putEmperorAt(x,z)
  ####
  ####def moveEnemyAt(self,enemyName,x,z) :
  ####  pj3d.setPosition(enemyName, 
  ####  x * 3 + 1.5, 0.5, z * 3 + 1.5 )
  ####
  def putArkAt(self,x,z) :
    self.create3dModel(self.mateList[3],self.daeList[3],
      "Mesh_0","ark")
    pj3d.setPosition("ark", 
      x * 3 + 1.5, 0.5, z * 3 + 2.0 )
  ####
  def putBox(self,x,z) :
    pj3d.createBox(f"box-z{z:02}-x{x:02}",
      3,3,3,0.0, ## Height(2);
      x * 3 + 1.5, self.boxCenterHeight, z * 3 + 1.5,
      0,0,255,255) ##Blue;Alpha255;
    pj3d.setPhysicsBodyStatic(f"box-z{z:02}-x{x:02}",
      4,1,0)##Static(catergory,contactTest,collision)
  ####
  def playSE(self,fileName) :
    seSrcAbsPath=lse.bundleAppPath + \
    "/PeterJohnAudios/" + fileName
    if os.path.isfile( seSrcAbsPath ) :
        sound.playSoundEffects( seSrcAbsPath )
  ####
  def playBGM(self,fileName) :
    bgmSrcAbsPath=lse.bundleAppPath + \
    "/PeterJohnAudios/" + fileName
    if os.path.isfile( bgmSrcAbsPath ) :
      sound.prepareBgm( bgmSrcAbsPath )
      sound.playBGM()
  ####
  def stopBGM(self) :
    sound.stopBGM()
  ####
  def getZXfromModel(self,modelName ) :
    import math
    fx, fy, fz = pj3d.getPosition( modelName )
    z = math.floor( fz / 3 ) ##FromZero;
    x = math.floor( fx / 3 ) ##FromZero;
    return z,x
  ####
  def getZXfromFZFX(self,fz,fx) :
    import math
    z = math.floor( fz / 3 ) ##FromZero;
    x = math.floor( fx / 3 ) ##FromZero;
    return z,x
  ####
  def createText(self,modelName,str,x,y,z) :
    pj3d.createText(modelName, 
   str, 
   0.1, #extrusionDepth;
   0.4, #fontSize;
   x,y,z, ##centerPosition;
   255,0,0,255, ##Red;Alpha255;
   0,255,0,255, ##Green;Alpha255;
   0,0,255,255) ##Blue;Alpha255;
  ####
  def showText(self) :
    self.createText("text",
    "All Men Are Created Equal",
    4.7,1.7,32.2)
  ####
  def hideText(self) :
    pj3d.removeFromParent("text")
  ####
  def showWin1(self) :
    tk.createRectangle("rect1",
    600,100, 1.0,
    20,635,65534,
    0,0,0,self.alpha)##HideBehind;
    tk.createLabel("lbl1",
    1.0,
    20,750,65534,
    35, ##FontSize;
    255,255,255,255)
    tk.setLabelWidth("lbl1",600)
    tk.setText("lbl1","Hello, Label Text.\nsecond line")
    ####
    scrWidth = tk.getScrWidth()
    scrHeight = tk.getScrHeight()
    if scrWidth > scrHeight :
      tk.setPosition("rect1",20,565-2)
      tk.setPosition("lbl1",20,680-2)
  def sayWin1(self,what) :
    tk.setText("lbl1",what)
  def hideWin1(self) :
    tk.removeFromCanvas("rect1")
    tk.removeFromCanvas("lbl1")
  ####
  def showWin2(self) :
    tk.title("")##Hide;showPos();;
    tk.updateMainLabel("")
    self.hideText()
    ####
    tk.createRectangle("rect2",
    585,425, 1.0,
    0,205,65534,
    0,0,0,self.alpha)##HideBehind;;
    tk.createLabel("lbl2",
    1.0,
    0,635,65534,
    35, ##FontSize;
    255,255,255,255)
    tk.setLabelWidth("lbl2",600)
    tk.setText("lbl2","Hello, Label Text.\nsecond line\nthird line")
    ####
    scrWidth = tk.getScrWidth()
    scrHeight = tk.getScrHeight()
    if scrWidth > scrHeight :
      tk.setPosition("rect2",0,130-2)
      tk.setPosition("lbl2",0,565-2)
  def hideWin2(self) :
    tk.removeFromCanvas("rect2")
    tk.removeFromCanvas("lbl2")
  ####
  def showWin3(self) :
    tk.title("")##Hide;showPos();;
    tk.updateMainLabel("")
    self.hideText()
    ####
    tk.createRectangle("rect3",
    585,425, 1.0,
    0,205,65535,
    0,0,0,self.alpha)##HideBehind;;
    tk.createLabel("lbl3",
    1.0,
    0,635,65535,
    35, ##FontSize;
    255,255,255,255)
    tk.setLabelWidth("lbl3",600)
    tk.setText("lbl3","Hello, Label Text.\nsecond line\nthird line")
    ####
    scrWidth = tk.getScrWidth()
    scrHeight = tk.getScrHeight()
    if scrWidth > scrHeight :
      tk.setPosition("rect3",0,130-2)
      tk.setPosition("lbl3",0,565-2)
  def hideWin3(self) :
    tk.removeFromCanvas("rect3")
    tk.removeFromCanvas("lbl3")
  def showText(self) :
    self.createText("text",
    "All Men Are Created Equal",
    4.7,1.7,32.2)
  def hideText(self) :
    pj3d.removeFromParent("text")
  ####
  def initGame(self) :
    self.mateList = [##indexFromZero;
    "ApostlePeter-Image_0.jpg",
    "ApostleJohn-Image_0.jpg",
    "ImperialJapaneseArmy-Image_0.jpg",
    "ArkOfCovenant-Image_0.jpg",
    "EmperorHirohito-Image_0.jpg"
    ]
    self.daeList = [##indexFromZero;
    "apostle_Peter_2_5_hea_0824100245_texture.dae",
    "apostle_John_2_5_head_0824093543_texture.dae",
    "imperial_Japanese_arm_0824095124_texture.dae",
    "ark_of_covenant_0825123932_texture.dae",
    "emperor_Hirohito_2_5__0824094315_texture.dae"
    ]
    self.create3dModel(self.mateList[0],self.daeList[0],
    "Mesh_0","fox")
    pj3d.setPosition("fox",5.0,0.5,34)
    ####create3dModel(self.mateList[1],self.daeList[1],
    ####  "Mesh_0","john")
    self.threeDimMap = [ ## 10x13;
      [1,1,1,1,1,1,1,1,1,1],
      [1,0,0,0,0,0,0,0,0,1],
      [1,0,1,1,0,1,1,1,0,1],
      [1,0,0,1,0,0,0,1,0,1],
      [1,1,0,1,1,1,0,1,1,1],
      [1,0,0,0,0,1,0,0,0,1],
      [1,0,1,1,1,1,1,1,0,1],
      [1,0,0,1,0,0,0,0,0,1],
      [1,1,0,1,1,1,0,1,1,1],
      [1,0,0,1,0,0,0,0,0,1],
      [1,0,1,1,0,1,1,1,0,1],
      [1,0,1,0,0,0,0,0,0,1],
      [1,1,1,1,1,1,1,1,1,1]
      ]
    self.boxCenterHeight=-1.0
    for z in range(len(self.threeDimMap)) :
      for x in range(len(self.threeDimMap[z])) :
        if self.threeDimMap[z][x] == 1 :
          self.putBox(x,z)
    ####
    self.bgmList = [##indexFromZero;
    "maou_bgm_fantasy06(Opening)(FieldMovementBefore).mp3",
    "maou_bgm_fantasy08(Seeking)(FiledMovementAfter).mp3",
    "maou_bgm_fantasy09(Horror).mp3",
    "maou_bgm_fantasy10(EternalPeace).mp3",
    "maou_bgm_fantasy12(Battle).mp3",
    "maou_game_event38(Zenmetsu).mp3"
    ]
    self.seList = [##indexFromZero;
    "maou_se_8bit07(SomethingGet)(Pin).wav",
    "maou_se_8bit14(SomethingGet)(KyuKyuKyuKyu).wav",
    "maou_se_8bit17(MonsterAppearedShort).wav",
    "maou_se_8bit22(Zuba).wav",
    "maou_se_8bit24(MonsterAppearedLong).wav",
    "maou_se_onepoint24(CorrectAnswer).wav",
    "maou_se_onepoint33(BadAnswer).wav"
    ]
    ####
    self.speed = 0.1
    self.cameraRotAngle = 0
    self.blenderAdjust = 90
    self.cameraDistMax = 2.2
    self.cameraDistMin = 1.9
    self.diffBase = 0.2 ##To Avoid Passing Through;
    self.cameraYmax = 1.9
    self.cameraYmin = 0.25
    self.cameraYdiff = 0.04
    self.angleBase = 5 ##Each Five Degrees;;
    self.diffAngle = 0
    self.beforeFx = 0
    self.beforeFz = 0
    self.contactDx = 0
    self.contactDz = 0
    self.eventX = -1
    self.eventY = -1
    self.evRightX = -1
    self.evRightY = -1
    ####
    self.foxLevelL = 0
    self.foxXP = 0
    self.foxAttackK = 0
    self.sumOfFoxAttackK = 0
    self.foxMaxHP = 10
    self.hitPointH = 10
    ####
    self.monsterLevelN = 0
    self.monsterKindM = 0
    self.monsterAttackJ = 0
    ####
    self.enemyName = "" ##1stStep
    self.existEnemy = 0 ##2ndStep
    ####
    self.battleTurnINIT = 0
    self.battleTurnFOX = 1
    self.battleTurnENEMY = 2
    self.battleTurnReplay = 3
    self.battleTurnConvSTOPfromFOX = 4
    self.battleTurnConvSTOPfromENEMY = 5
    self.battleTurnLastWordContinue = 6
    self.battleTurnLastWordContinue2 = 7
    self.battleTurnLastWordEnd = 8
    self.battleTurnEpilogContinue = 9
    self.battleTurnEpilogContinue2 = 10
    self.battleTurnEpilogEnd = 11
    self.battleTurnEND = 12
    ####
    self.battleTurn = self.battleTurnINIT
    ####
    self.win3TurnINIT = 0
    self.win3TurnAskTouch3Continue = 1
    self.win3TurnAskTouch3Continue2 = 2
    self.win3TurnAskTouch3Continue3 = 3
    self.win3TurnAskTouch3Continue4 = 4
    self.win3TurnAskTouch3End = 5
    self.win3TurnEpilogContinue = 6
    self.win3TurnEpilogStartOver = 7
    self.win3Turn = self.win3TurnINIT
    self.playBGM(self.bgmList[0])##Opening;
    ###
    self.alpha=80
    self.showWin3()
    self.sayWin3AskTouch3Continue(f"ApostlePeter Got a Commandment from Jesus Christ in order to preach the Gospel and save all the people from the Sins to worship Evil idol.")
    ####
    self.d = (90/180) * math.pi
    self.rotateCameraAroundFox( self.cameraRotAngle )
    ####
    ##self.arkX = 2 ##Left;;
    ##self.arkZ = 7 ##Top;;
    ##self.arkX = 1 ##Left;;
    ##self.arkZ = 1 ##Top;;
    ####
    self.arkX = 4 ##Left;;
    self.arkZ = 11 ##Top;;
    self.putArkAt(self.arkX, self.arkZ)
    pj3d.eulerAngles("ark",0,2*self.d,0) ##Line315;
    self.empX = 1 ##Left;;
    self.empZ = 10 ##Bottom;;
    ####
  ####
  def dist(self, fx, fy, fz, cx, cy, cz ) :
    dist = math.sqrt(math.pow(fx - cx,2)+math.pow(fy-cy,2)+math.pow(fz-cz,2))
    if dist < 0.001 :
      dist = 0.001
    return dist
  ####
  def rotateAaroundB(self, nameA, nameB, angle) :
    angle = angle + self.blenderAdjust
    fx,fy,fz = pj3d.getPosition(nameB)
    cx,cy,cz = pj3d.getPosition(nameA)
    dist = self.dist(fx,fy,fz,cx,cy,cz)
    if dist > self.cameraDistMax :
      dist = self.cameraDistMax
    if dist < self.cameraDistMin :
      dist = self.cameraDistMin
    dx = dist * math.cos((math.pi/180)*angle)
    if dx >= self.cameraDistMax :
      dx = self.cameraDistMax
    dz = dist * math.sin((math.pi/180)*angle)
    if dz >= self.cameraDistMax :
      dz = self.cameraDistMax
    cx = fx + dx
    cz = fz + dz
    pj3d.setPosition(nameA,cx, cy, cz ) ##Line85;;
  ####
  def rotateCameraAroundFox(self, angle) :
    self.rotateAaroundB("camera","fox",angle)
  ####
  def showPos(self) :
    fx,fy,fz = pj3d.getPosition("fox")
    cx,cy,cz = pj3d.getPosition("camera")
    z,x = self.getZXfromModel("fox")
    pj3d.setPosition("omniLight",cx,4,cz)##MakeGreenFloor;
    dist = self.dist(fx,fy,fz,cx,cy,cz)
    ####
    if self.win3Turn != self.win3TurnINIT :
      tk.title("")
      tk.updateMainLabel("")
      return
    if self.battleTurn != self.battleTurnINIT :
      tk.title("")
      tk.updateMainLabel("")
      return
    ####
    ##tk.title(f"(fx,fy,fz);({fx:.2f},{fy:.2f},{fz:.2f})\n")
    ##tk.appendTitleLabel(
    ##  f"(x,z);({x:2d},{z:2d})\n")
    ##tk.appendTitleLabel(f"(cx,cy,cz);({cx:.2f},{cy:.2f},{cz:.2f})\n")
    ##tk.appendTitleLabel(f"cameraRotAngle;{self.cameraRotAngle},dist;{dist:.2f}")
    tk.updateMainLabel(f"(fx,fy,fz);({fx:.2f},{fy:.2f},{fz:.2f})\n" +
     f"(x,z);({x:2d},{z:2d})\n" +
     f"(cx,cy,cz);({cx:.2f},{cy:.2f},{cz:.2f})\n" +
     f"cameraRotAngle;{self.cameraRotAngle},dist;{dist:.2f}")
  ####
  def keyPress(self, eventKeySym):
    ####tk.updateMainLabel("eventKeySym:" + eventKeySym)
    if eventKeySym == "Up" :##ResetGame;;
      self.resetGame()
      return
    elif eventKeySym == "ControlP" : ##forTestUse;
      pj3d.changePortRaitGamePadToHistoricMode()
      return
    elif eventKeySym == "ControlN" : ##forTestUse;
      pj3d.changePortRaitGamePadToThreeDimMode()
      return
  ####
  def contact(self, contactNodeA, contactNodeB, contactNormalX, contactNormalY, contactNormalZ ):
    if str(contactNodeA) == "fox" or str(contactNodeB) == "fox" :
      self.eventX = -1 ##To Stop Motion;;
      self.eventY = -1 ##To Stop Motion;;
      fx,fy,fz = pj3d.getPosition("fox")
      ##
      diffFx = fx - self.beforeFx
      diffFz = fz - self.beforeFz
      ####
      if diffFx >= 0 :
        dx =  -math.fabs( contactNormalX )
      else :
        dx = math.fabs( contactNormalX )
      ####fy = fy + contactNormalY
      if diffFz >= 0 :
        dz = -math.fabs( contactNormalZ )
      else :
        dz = math.fabs( contactNormalZ )
      ####tk.updateMainLabel(f"nodeA;{str(contactNodeA)}, nodeB;{str(contactNodeB)}, normal;({contactNormalX:.2f},{contactNormalY:.2f},{contactNormalZ:.2f})")
      self.moveFoxContact(fx,fy,fz,dx,dz)
  ####
  def moveFoxContact(self, fx,fy,fz,dx,dz) :
    self.contactDx = dx
    self.contactDz = dz
  ####
  def motion(self, eventX, eventY):
    ####if eventX != -1 and eventY != -1 :
    ####  tk.updateMainLabel("(eventX,eventY):("+ str(eventX) + "," + str(eventY) + ")" )
    self.eventX = eventX
    self.eventY = eventY
  ####
  def motionRight(self, evRightX, evRightY):
    ####if evRightX != -1 and evRightY != -1 :
    ####  tk.updateMainLabel("(evRightX,evRightY):("+ str(evRightX) + "," + str(evRightY) + ")" )
    self.evRightX = evRightX
    self.evRightY = evRightY
  ####
  def turnFront(self) :
    y = 0 - self.cameraRotAngle/90
    pj3d.eulerAngles("fox",0*self.d,y*self.d,0) ##Front
  ##
  def turnRight(self) :
    y = 1 - self.cameraRotAngle/90
    pj3d.eulerAngles("fox",0*self.d,y*self.d,0) ##Right
  ##
  def turnRear(self) :
    y = 2 - self.cameraRotAngle/90
    pj3d.eulerAngles("fox",0*self.d,y*self.d,0) ##Rear
  ##
  def turnLeft(self) :
    y = 3 - self.cameraRotAngle/90
    pj3d.eulerAngles("fox",0*self.d,y*self.d,0) ##Left
  ####
  def motionFromGameLoop(self) :
    if self.eventX == -1 and self.eventY == -1 :
      return
    ####
    fx,fy,fz = pj3d.getPosition("fox")
    cx,cy,cz = pj3d.getPosition("camera")
    dist = self.dist(fx,fy,fz,cx,cy,cz)
    ####m1 = (fz-cz)/(fx-cx)
    ####m2 = -(fx-cx)/(fz-cz)
    dx = 0
    dy = 0
    if self.eventX  >= 320 + 64 : ##Right
      self.turnRight()
      dx =  - (fz-cz)/dist
      dz = (fx-cx)/dist
      self.moveFox(fx,fy,fz,dx,dz)
    elif self.eventX < 320 - 64 : ##Left
      self.turnLeft()
      dx =  (fz-cz)/dist
      dz =  - (fx-cx)/dist
      self.moveFox(fx,fy,fz,dx,dz)
    ####
    if self.eventY >= 240 + 48 :##Rear
      self.turnRear()
      dx =  (fx-cx)/dist
      dz = (fz-cz)/dist
      self.moveFox(fx,fy,fz,dx,dz)
    elif self.eventY < 240 - 48 :##Front
      self.turnFront()
      dx = - (fx-cx)/dist
      dz = - (fz-cz)/dist
      self.moveFox(fx,fy,fz,dx,dz)
    ####
    self.rotateCameraAroundFox( self.cameraRotAngle )
  ####
  def motionRightFromGameLoop(self) :
    if self.evRightX == -1 and self.evRightY == -1 :
      return
    ####
    fx,fy,fz = pj3d.getPosition("fox")
    cx,cy,cz = pj3d.getPosition("camera")
    dist = self.dist(fx,fy,fz,cx,cy,cz)
    dx = 0
    dy = 0
    if self.evRightY >= 240 + 48 :##Rear
      cy = cy + self.cameraYdiff
      if cy >= self.cameraYmin and cy <= self.cameraYmax :
        pj3d.setPosition("camera",cx, cy, cz)
        return
    elif self.evRightY < 240 - 48 :##Front
      cy = cy - self.cameraYdiff
      if cy >= self.cameraYmin and cy <= self.cameraYmax :
        pj3d.setPosition("camera",cx, cy, cz)
        return
    ####
    if self.evRightX  >= 320 + 64 : ##Right;BackGround Goes Left;
      self.diffAngle = self.angleBase
    elif self.evRightX  < 320 - 64 : ##Left;BackGround Goes Right;
      self.diffAngle = -self.angleBase
  ####
  def motionCanvas(self, evCanvasX, evCanvasY):
    pass ##YassunAdd;2025-0914;
    ####if evCanvasX != -1 and evCanvasY != -1 :
    ####  tk.updateMainLabel("(evCanvasX,evCanvasY):(" + str(evCanvasX) + "," + str(evCanvasY) + ")" )
  ####
  def moveFox(self, fx,fy,fz,dx,dz) :
    self.beforeFx = fx
    self.beforeFz = fz
    fx = fx + dx * self.diffBase
    fz = fz + dz * self.diffBase
    ####
    z,x = self.getZXfromFZFX(fz,fx)
    if self.threeDimMap[z][x] == 1 :
      return
    ####
    pj3d.setPosition("fox", fx, fy, fz)
    ####
    self.turnEulerAngles("text")
    ####
    ####lse.print(f"moveFox();win3Turn;{self.win3Turn},battleTurn;{self.battleTurn},monsterBaseN;{self.monsterLevelN},existEnemy;{self.existEnemy}")
    if self.monsterLevelN == 0 and x == self.arkX and z == self.arkZ :
      pj3d.removeFromParent( "ark" )
      self.monsterLevelN = 2
      self.foxLevelL = self.foxLevelL + 1
      ####showWin2()
      self.stopBGM()
      self.playSE(self.seList[0])##SomethingGet;
      self.playBGM(self.bgmList[1])##FieldMovementAfter;
      self.showWin3()
      self.sayWin3AskTouch3End(f"You Got 'CovenantBox'!!")
      self.foxMaxHP = 15
      if self.hitPointH < 15 :
        self.hitPointH = 15
      return
    if self.monsterLevelN == 2 and x == self.empX and z == self.empZ :
      self.monsterLevelN = 4
    if self.existEnemy == 1 :##AvoidAppearingMultipleEnemy;
      return
    ####
    import random ##Line557;
    if self.monsterLevelN < 2 and random.randint(1,200) == 1 :
      self.setEnemyName()
    elif self.monsterLevelN == 2 and random.randint(1,150) == 1 :
      self.setEnemyName()
    elif self.monsterLevelN == 4 and random.randint(1,10) == 1 :
      self.setEnemyName()
  ####
  def updateWin1(self) :
    ##fString Can Specify String Length as {fullName:length}.
    if self.enemyFullName == "" :
      self.sayWin1(f"ApostlePeter;HP;{self.hitPointH:3d},LV;{self.foxLevelL},XP;{self.foxXP}\n")
    else :
      self.sayWin1(f"ApostlePeter;HP;{self.hitPointH:3d},LV;{self.foxLevelL},XP;{self.foxXP}\n{self.enemyFullName};HP;{self.enemyHitPoint:3d},LV;{self.monsterLevelN}")
  ####
  def sayWin2fromFOX(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [3] to GoNext.")
    self.battleTurn = self.battleTurnConvSTOPfromFOX
  ####
  def sayWin2FoxTurn(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [1] for CastTheDemonOutOf.")
    self.battleTurn = self.battleTurnFOX
  ####ArmyLastWordContinue;
  def sayWin2fromENEMY(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [3] to GoNext.")
    self.battleTurn = self.battleTurnConvSTOPfromENEMY
  ####LastWordContinue;;
  def sayWin2LastWordContinue(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [3] to GoNext.")
    self.battleTurn = self.battleTurnLastWordContinue
  ####LastWordContinue2;;
  def sayWin2LastWordContinue2(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [3] to GoNext.")
    self.battleTurn = self.battleTurnLastWordContinue2
  ####LastWordEnd;;
  def sayWin2LastWordEnd(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [3] to GoNext.")
    self.battleTurn = self.battleTurnEND
  ####EpilogContinue;;
  def sayWin2EpilogContinue(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [3] to GoNext.")
    self.battleTurn = self.battleTurnEpilogContinue
  ####EpilogContinue2;;
  def sayWin2EpilogContinue2(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [3] to GoNext.")
    self.battleTurn = self.battleTurnEpilogContinue2
  ####EpilogEnd;;
  def sayWin2EpilogEnd(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [4] to StartOver.")
    self.battleTurn = self.battleTurnEpilogEnd
  ####
  def sayWin2BattleReplay(self, what) :
    tk.setText("lbl2",f"{what}\ntouch [4] to StartOver.")
    self.battleTurn = self.battleTurnReplay
  ####
  def sayWin3AskTouch3End(self, what) :
    tk.setText("lbl3",f"{what}\ntouch [3] to GoNext.")
    self.win3Turn = self.win3TurnAskTouch3End
  ####
  def sayWin3AskTouch3Continue(self, what) :
    tk.setText("lbl3",f"{what}\ntouch [3] to GoNext.")
    self.win3Turn = self.win3TurnAskTouch3Continue
  ####
  def sayWin3AskTouch3Continue2(self, what) :
    tk.setText("lbl3",f"{what}\ntouch [3] to GoNext.")
    self.win3Turn = self.win3TurnAskTouch3Continue2
  ####
  def sayWin3AskTouch3Continue3(self, what) :
      tk.setText("lbl3",f"{what}\ntouch [3] to GoNext.")
      self.win3Turn = self.win3TurnAskTouch3Continue3
  ####
  def sayWin3AskTouch3Continue4(self, what) :
      tk.setText("lbl3",f"{what}\ntouch [3] to GoNext.")
      self.win3Turn = self.win3TurnAskTouch3Continue4
####
  def sayWin3TurnEpilogContinue(self, what) :
    tk.setText("lbl3",f"{what}\ntouch [3] to GoNext.")
    self.win3Turn = self.win3TurnEpilogContinue
 ####
  def sayWin3TurnEpilogStartOver(self, what) :
    tk.setText("lbl3",f"{what}\ntouch [4] to StartOver.")
    self.win3Turn = self.win3TurnEpilogStartOver
 ####
  def setEnemyName(self) :
    if self.enemyName != "" :##AlreadySet;;
      return
    ##
    if self.monsterLevelN < 2 :
      self.monsterKindM = random.randint(0,3) + self.monsterLevelN + 1 ##3,4,5,6;;
    elif self.monsterLevelN == 2 :
      self.monsterKindM = random.randint(0,2) + self.monsterLevelN + 2 ##6,7,8;Adjust1;
    elif self.monsterLevelN == 4 :
      self.monsterKindM = random.randint(0,1) + self.monsterLevelN + 3 ##7,8;Adjust2;
    ####self.enemyHitPoint = self.monsterLevelN * 5 ##5,10,15;;
    if self.monsterLevelN < 2 :
          self.enemyHitPoint = 5
    elif self.monsterLevelN == 2 :
          self.enemyHitPoint = 10
    elif self.monsterLevelN == 4 :
          self.enemyHitPoint = 15
    if self.monsterKindM >=1 and self.monsterKindM <= 7 :
      self.enemyName = "army"
      self.enemyFullName = "ImperialJaBaalArmy"
    elif self.monsterKindM == 8 :
      self.enemyName = "emperor"
      self.enemyFullName = "EvilJaBaalEmperor"
    ##
    self.setExistEnemy()
  ####
  def getAngle(self) :
    if self.cameraRotAngle >= 315 or self.cameraRotAngle < 45 :##OR;CameraSeesRear
      angle = 0 ##EnemySeesFront
    elif self.cameraRotAngle >= 45 and self.cameraRotAngle <  135 :##CameraSeesRight
      angle = -1 ##EnemySeesLeft
    elif self.cameraRotAngle >= 135 and self.cameraRotAngle <= 225 :##CameraSeesFront
      angle = 2 ##EnemySeesRear
    elif self.cameraRotAngle >= 225 and self.cameraRotAngle < 315 :##CameraSeesLeft
      angle = 1 ##EnemySeesRight
    return angle
  ####
  def turnEulerAngles(self,modelName) :
    angle = self.getAngle()
    pj3d.eulerAngles(modelName,
        0,self.d*angle,0)
  ####
  def setExistEnemy(self) :
    ####lse.print(f"existEnemy;{self.existEnemy}")
    ####self.sayWin2fromFOX(f"existEnemy;{self.existEnemy}")
    if self.enemyName == "" :
      return
    if self.existEnemy == 1 :
      return
    ##
    z,x = self.getZXfromModel("fox")
    if self.cameraRotAngle >= 315 or self.cameraRotAngle < 45 :##OR;CameraSeesRear
      enemyX = x
      enemyZ = z - 1
    elif self.cameraRotAngle >= 45 and self.cameraRotAngle <  135 :##CameraSeesRight
      enemyX = x + 1
      enemyZ = z
    elif self.cameraRotAngle >= 135 and self.cameraRotAngle <= 225 :##CameraSeesFront
      enemyX = x
      enemyZ = z + 1
    elif self.cameraRotAngle >= 225 and self.cameraRotAngle < 315 :##CameraSeesLeft
      enemyX = x - 1
      enemyZ = z
    self.enemyAngle = self.getAngle()
    ##
    ##sayWin2(f"enemyZ;{enemyZ},enemyX;{enemyX}")
    if self.win3Turn != self.win3TurnINIT :
      self.enemyName = "" ##resetEnemyName;;
      return
    ##
    if enemyZ == self.arkZ and enemyX == self.arkX :
      self.enemyName = "" ##resetEnemyName;;
      return
    ####
    ####lse.print(f"enemyZ;{enemyZ},enemyX;{enemyX}")
    if self.threeDimMap[enemyZ][enemyX] == 0 :
      self.putEnemyAt(self.enemyName,enemyX,enemyZ)
      self.turnEulerAngles(self.enemyName)
      self.existEnemy = 1
      self.showWin1()
      self.updateWin1()
      self.showWin2()
      self.stopBGM()
      self.playSE(self.seList[4])##Appeared!!
      if self.enemyName == "army" :
        self.playBGM(self.bgmList[4])##Battle
      elif self.enemyName == "emperor" :
        self.playBGM(self.bgmList[2])##Horror
      self.sayWin2fromFOX(f"{self.enemyFullName} Appeared!!")
      return
    else :
      self.enemyName = "" ##resetEnemyName;;
  ####
  def resetGame(self) :
    if self.enemyName == "army" :
      pj3d.removeFromParent("army")
    elif self.enemyName == "emperor" :
      pj3d.removeFromParent("emperor")
    if self.enemyName != "" :
      self.hideWin1()
      self.hideWin2()
    if self.win3Turn != self.win3TurnINIT :
      self.hideWin3()
    tk.removeAllFromCanvas()
    ####
    self.initGame()
  ####
  def button(self, eventNum):
    ####tk.updateMainLabel("eventNum:" + str(eventNum))
    ####
    if self.win3Turn == self.win3TurnAskTouch3Continue :
      if eventNum == 3 :
        self.sayWin3AskTouch3Continue2(f"So ApostlePeter Came to JaBaal, which was Controlled by Evil Religion 'State-Shinto' and Evil Political Party 'JaBaal Conference'.")
        return
    ####
    if self.win3Turn == self.win3TurnAskTouch3Continue2 :
      if eventNum == 3 :
        self.sayWin3AskTouch3Continue3(f"Most Nation people have Sufferred from the Political Curruption and the Personal Use of Politics By the EvilJaBaalEmperor and his government.")
        return
    ##
    if self.win3Turn == self.win3TurnAskTouch3Continue3 :
      if eventNum == 3 :
        self.sayWin3AskTouch3Continue4(f"One more thing, there's the Covenant Box which Heavenly Father gave Israel people and which was Stolen by the EvilJaBaalEmperor and his government.")
        return
    ##
    if self.win3Turn == self.win3TurnAskTouch3Continue4 :
      if eventNum == 3 :
        self.sayWin3AskTouch3End(f"There are 2 of Game Rules.\n1) Get 'CovenantBox'.\n2) Come Back Here, at the StartingPoint, and then Defeat EvilJaBaalEmperor in order to save the nation people from the Sins to worship Evil idol.")
        return
    ####
    if self.win3Turn == self.win3TurnAskTouch3End :
      if eventNum == 3 :##
        self.hideWin3()
        self.showText()
        self.win3Turn = self.win3TurnINIT
        return
    ####
    elif self.win3Turn == self.win3TurnEpilogContinue :
      if eventNum == 3 :
        self.sayWin3TurnEpilogStartOver(
              f"EvilJaBaalEmperor and his government Killed Three Million JaBaal people and Thirty Million Asian people in order to get Money from the War-Business.\nHeavenly Father Judges EvilJaBaalEmperor and his government.[GAME END]")
        return
    ####
    if self.win3Turn == self.win3TurnEpilogStartOver :
      if eventNum == 4 :##StartOver;
        self.hideWin3()
        self.resetGame()
        return
    ####
    if self.battleTurn == self.battleTurnReplay :
      if eventNum == 4 :##StartOver;;
        self.resetGame()
        return
    elif self.battleTurn == self.battleTurnEND :
      if eventNum == 3 :
        pj3d.removeFromParent( self.enemyName )
        self.enemyName = "" ##1stStep
        self.enemyFullName = "" ##1stStep
        self.existEnemy = 0 ##2ndStep
        self.updateWin1()
        self.hideWin1()
        self.hideWin2()
        self.showText()
        self.stopBGM()
        if self.monsterLevelN < 2 :
          self.playBGM(self.bgmList[0])##Opening;FieldMovementBefore;
        else :
          self.playBGM(self.bgmList[1])##FieldMovementAfter;
        self.battleTurn = self.battleTurnINIT
        return
    ####
    elif self.battleTurn == self.battleTurnConvSTOPfromFOX :
      if eventNum == 3 :
        if self.enemyHitPoint > 0 :##BattleContinue;
          self.battleTurn = self.battleTurnENEMY
          return
        elif self.enemyHitPoint <= 0 : ##PeterWon;
          self.hitPointH = self.foxMaxHP
          self.foxXP = self.foxXP + self.sumOfFoxAttackK
          self.levelUpXP = 20 + self.foxLevelL * 5
          if self.foxXP >= self.levelUpXP :
            self.foxLevelL = self.foxLevelL + 1
            self.foxXP = self.foxXP - self.levelUpXP
            if self.enemyName == "army" :
              self.sayWin2LastWordContinue(
              f"Peter Cast All the Demons Out of {self.enemyFullName}\nPeter Got {self.sumOfFoxAttackK}Experience.\nPeter's Level became {self.foxLevelL}.")
              self.sumOfFoxAttackK = 0
              return
            elif self.enemyName == "emperor" :
              self.sayWin2LastWordContinue(
              f"Peter Defeated {self.enemyFullName}\nPeter Got {self.sumOfFoxAttackK}Experience.\nPeter's Level became {self.foxLevelL}.")
              self.sumOfFoxAttackK = 0
              return
          else :
            if self.enemyName == "army" :
              self.sayWin2LastWordContinue(
              f"Peter Cast All the Demons Out of {self.enemyFullName}\nPeter Got {self.sumOfFoxAttackK}Experience.")
              self.sumOfFoxAttackK = 0
              return
            elif self.enemyName == "emperor" :
              self.sayWin2LastWordContinue(
              f"Peter Defeated {self.enemyFullName}\nPeter Got {self.sumOfFoxAttackK}Experience.")
              self.sumOfFoxAttackK = 0
              return
          ####
    elif self.battleTurn == self.battleTurnLastWordContinue :
      if eventNum == 3 :
        if self.enemyName == "army" :
          self.stopBGM()
          self.playBGM(self.bgmList[3])##EternalPeace;
          self.sayWin2LastWordContinue2(
              f"Thank you ApostlePeter!!\nWe didn't want to go to this war. But if we didn't go there, the EvilJaBaalEmperor and his government MUST Have Killed our Families.")
          return
        elif self.enemyName == "emperor" :
          self.sayWin2EpilogContinue(
              f"How Strong TRUE GOD power is!!\nDon't kill me. I'm not Bad At All. I Can Push All the war responsibilities to my subordinates. Kill my subordinates instead of me. I don't want to die.")
          return
    elif self.battleTurn == self.battleTurnLastWordContinue2 :
      if eventNum == 3 :
        if self.enemyName == "army" :
          self.sayWin2LastWordEnd(
              f"Now we Repent and Believe Jesus is the Saviour. Please Save Nation People and this country from the EvilJaBaalEmperor and his government.")
          return
    elif self.battleTurn == self.battleTurnEpilogContinue :
      if eventNum == 3 :
        pj3d.removeFromParent( self.enemyName )
        self.enemyName = "" ##1stStep
        self.enemyFullName = "" ##1stStep
        self.existEnemy = 0 ##2ndStep
        self.updateWin1()
        self.hideWin1()
        self.hideWin2()
        self.showText()
        self.battleTurn == self.battleTurnEND
        self.stopBGM()
        self.playBGM(self.bgmList[3])##EternalPeace;
        self.showWin3() ####SHOW WINDOW THREE;;
        self.sayWin3TurnEpilogContinue(
              f"EvilJaBaalEmperor and his government have Deceived Nation People for 1400 years since year 700 as if EvilJaBaalEmperor WERE offspring of any god using FAKE books 'Kojiki' and 'NihonShoki'.")
        return
      ####
    elif self.battleTurn == self.battleTurnEpilogEnd :
      if eventNum == 4 :
        self.hideWin3()
        self.battleTurn = self.battleTurnINIT
        self.resetGame()
        return
    ####
    elif self.battleTurn == self.battleTurnConvSTOPfromENEMY :
      if eventNum == 3 :
        if self.hitPointH >= 0 :##battleContinue
          ####self.battleTurn = self.battleTurnFOX
          self.sayWin2FoxTurn(f"Peter's Turn")
          return
        elif self.hitPointH < 0 :
          self.stopBGM()
          self.playBGM(self.bgmList[5])##Zenmetsu
          self.sayWin2BattleReplay(f"Peter Died.")
          return
    ####
    elif self.battleTurn == self.battleTurnFOX :
      if eventNum == 1 :
        self.monsterAttackJ = random.randint(0, self.monsterKindM - 1 )
        self.foxAttackK = random.randint(0, 3) + self.foxLevelL
        if self.monsterAttackJ <= self.foxAttackK :
          self.enemyHitPoint = self.enemyHitPoint - self.foxAttackK
          self.sumOfFoxAttackK = self.sumOfFoxAttackK + self.foxAttackK
          self.updateWin1()
          self.playSE(self.seList[5])##CorrectAnswer
          if self.enemyName == "army" :
            self.sayWin2fromFOX(f"Peter's Turn\nPeter Cast {self.foxAttackK:3d} Demons Out of {self.enemyFullName}")
            return
          if self.enemyName == "emperor" :
            self.sayWin2fromFOX(f"Peter's Attack\nPeter Gave {self.foxAttackK:3d}Damage to {self.enemyFullName}")
            return
  ####
  def gameLoop(self) :
    self.motionFromGameLoop()
    self.motionRightFromGameLoop()
    if self.diffAngle != 0 :
      self.cameraRotAngle = ( self.cameraRotAngle + self.diffAngle ) % 360 ## -90 = (-1)*360 + 270; (-90 % 360)->270, Needs to be Plus Number;
      self.rotateCameraAroundFox( self.cameraRotAngle )
      self.diffAngle = 0
    ####
    fx,fy,fz = pj3d.getPosition("fox")
    if self.contactDx != 0 :
      fx += self.contactDx
      self.contactDx = 0
    if self.contactDz != 0 :
      fz += self.contactDz
      self.contactDz = 0
    ####
    z,x = self.getZXfromFZFX(fz,fx)
    if self.threeDimMap[z][x] == 0 :
      pj3d.setPosition("fox",fx,fy,fz)
    self.showPos()
    ####
    if self.enemyName == "" :##NeedThisToAvoidBug;
      return
    if self.existEnemy == 0 :
      return
    ##
    if self.battleTurn != self.battleTurnENEMY :
      return
    self.enemyBattleTurn()
  ####
  def enemyBattleTurn(self) :
    if self.battleTurn == self.battleTurnENEMY :
      self.monsterAttackJ = random.randint(0, self.monsterKindM - 1 )
      self.foxAttackK = random.randint(0, 3) + self.foxLevelL
      if self.monsterAttackJ > self.foxAttackK :
        self.hitPointH = self.hitPointH - self.monsterAttackJ
        self.updateWin1()
        self.playSE(self.seList[6])##BadAnswer
        self.sayWin2fromENEMY(f"{self.enemyFullName}'s Attack\nPeter Received {self.monsterAttackJ:3d}Damage.")
      else : ##ExitFromInfiniteLoop;;
        self.sayWin2fromENEMY(f"{self.enemyFullName}'s Attack\nPeter Avoided the Attack.")
#s11BoilerPlateTest.py;;08:01am,oct2nd,2026
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002") ##YassunAdd;2026-0615;
lse.errToFile()
####
import os
import shutil
####
import pjSpeech as sp ##YassunAdd;2026-0422;
####
import pjPickerView as pv ##YassunAdd;2026-0630;
####
class pjBoilerPlate :
  def __init__(self) :
    self.initGame()
  ####
  def initGame(self) :
    tk.updateMainLabel("") ## Clear the message(If you See this,\\nOnce)At IntroScene.swift;YassunAdd;2026-0429;
    pj.forceFreeMemoryMBytes(100) ##YassunAdd;2026-0404;
    self.eventX = -1
    self.eventY = -1
    self.evRightX = -1
    self.evRightY = -1
    ####
    self.scrWidth = tk.getScrWidth()
    self.scrHeight = tk.getScrHeight()
    self.iPhone6dot5inchHeightPortRait = 896 ##YassunAdd;2026-0701;
    self.iPhone6dot5inchHeightLandScape = 414 ##YassunAdd;2026-0701;
    self.iPhone6dot5inchWidthPortRait = 414 ##YassunAdd;2026-0701;
    self.iPhone6dot5inchWidthLandScape = 896 ##YassunAdd;2026-0701;
    if self.scrHeight > self.scrWidth : ## PortRait;
      self.ratioX = self.scrWidth / self.iPhone6dot5inchWidthPortRait
      self.ratioY = self.scrHeight / self.iPhone6dot5inchHeightPortRait
    else : ## LandScape;
      self.ratioX = self.scrWidth / self.iPhone6dot5inchWidthLandScape
      self.ratioY = self.scrHeight / self.iPhone6dot5inchHeightLandScape
    ####
    self.settingMode = -1 ##YassunAdd;2026-0701;
    self.settingWeekAndDay = 100 ##YassunAdd;2026-0701;
    self.settingChapter = 200 ##YassunAdd;2026-0701;
    self.settingVerse = 300 ##YassunAdd;2026-0701;
    self.zero=0 ##YassunAdd;2026-0705;
    self.one=1 ##YassunAdd;2026-0705;
    ####
    import os
    #pj.changeFromEnglishKeyToGamePad()
    pj.changeFromGamePadToEnglishKey()
    ####
    tk.setSysLabelFontSize("mainLabel",22)
    tk.setSysLabelFontSize("titleLabel",22) ##YassunAdd;2026-0423;
    tk.setSysLabelFontSize("inputResultLabel",22) ##YassunAdd;2026-1002;
    ####
    tk.setSysLabelFontColor("mainLabel",0,0,0,255) ##BLACK;
    tk.setSysLabelFontColor("titleLabel",0,0,0,255) ##BLACK;
    ####
    tk.setSysSpriteColor("mainSprite",180,230,180,255) ##LightGray With a Little LightGreen;
    tk.setSysSpriteColor("titleSprite",200,250,200,255) ##LightGray With a Little LightGreen;
    ####
    if self.scrWidth <= self.scrHeight :
      self.initPortRait()
    else :
      self.initLandScape()
    ##fx,fy = tk.getCanvasScaleList()
    ##tk.setCanvasScale(fx, fy * 1.2 )
    tk.setCanvasColor(0,200,200,255) ##transParent;
    ####
    sound.setTouchesMovedOff() ## Avoid AutoRepeat;YassunAdd;2026-0406;
    sound.setTouchesEndedOff() ## Avoid AutoRepeat;YassunAdd;2026-0406;
    ####
    return ##YassunAdd;2026-1001;;
  ####
  def initLandScape(self) :
    if self.scrWidth > self.scrHeight : ##LandScape
      self.initLandScape896()
  ####
  def initLandScape896(self) :
    if 1 == 1 :
    #//MARK: -(py310) yassun@MacBookAir PeterJohn % grep Node.name IntroScene.swift
      #//MARK: -if scnScene.rootNode.name != nil {
      #//MARK: -log("scnScene.rootNode.name;"+scnScene.rootNode.name!)
      #//MARK: -log("scnScene.rootNode.name is Nil.")
      #//MARK: -scnScene.rootNode.name = "scnSceneRootNode"
      #//MARK: -if scnScene.rootNode.name != nil {
      #//MARK: -log("scnScene.rootNode.name;"+scnScene.rootNode.name!)
      #//MARK: -log("scnScene.rootNode.name is Nil.")
      #//MARK: -omniLightNode.name = "omniLight"
      #//MARK: -ambientLightNode.name = "ambientLight"
      #//MARK: -threeDimNode.name = "ThreeDim"
      #//MARK: -cameraNode.name="camera"
      #//MARK: -tempNode.name = name2
      #//MARK: -canvasSpriteNode.name = "Canvas"
      tk.setSysSpriteSize("Canvas",
        433* self.ratioX, 300* self.ratioY )
      tk.setSysSpritePosition("Canvas",
        248 * self.ratioX, 100 * self.ratioY )
      #//MARK: -mainSpriteNode.name = "mainSprite"//YassunAdd;2026-0404;
      tk.setSysSpriteSize("mainSprite",
        433* self.ratioX, 45.54 * self.ratioY )
      tk.setSysSpritePosition("mainSprite",
        248* self.ratioX, 351.9 * self.ratioY )
      #//MARK: -mainLabelNode.name = "mainLabel"//YassunAdd;2025-0930;;
      tk.setSysLabelPosition("mainLabel",
        248 * self.ratioX, 393.3 * self.ratioY )
      #//MARK: -titleSpriteNode.name = "titleSprite"//YassunAdd;2026-0404;
      tk.setSysSpriteSize("titleSprite",
        433* self.ratioX, 200 * self.ratioY )
      tk.setSysSpritePosition("titleSprite",
        248* self.ratioX, 150* self.ratioY )
      #//MARK: -titleLabelNode.name = "titleLabel"//YassunChanged;2025-0930;
      tk.setSysLabelPosition("titleLabel",
        250 * self.ratioX, 350* self.ratioY )
      #//MARK: -inputPromptSpriteNode.name = "inputPromptSprite"//YassunAdd;2026-0916;
      tk.setSysSpritePosition("inputPromptSprite",
        250 * self.ratioX, 60* self.ratioY )
      tk.setSysSpriteSize("inputPromptSprite",
       433*self.ratioX,40* self.ratioY )
      #//MARK: -inputPromptLabelNode.name = "inputPromptLabel"
      tk.setSysSpritePosition("inputPromptLabel",
        381.294 * self.ratioX, 400 * self.ratioY )
      #//MARK: -inputResultCursorSpriteNode.name = "inputResultCursorSprite"//YassunAdd;2026-0916;
      tk.setSysSpritePosition("inputResultCursorSprite",
        250* self.ratioX, 25*self.ratioY )
      #//MARK: -inputResultSpriteNode.name = "inputResultSprite"//YassunAdd;2026-0617;
      tk.setSysSpritePosition("inputResultSprite",
        250* self.ratioX, 20*self.ratioY )
      tk.setSysSpriteSize("inputResultSprite",
        433*self.ratioX, 40 * self.ratioY )
      #//MARK: -inputResultLabelNode.name = "inputResultLabel"//YassunAdd;2026-0617;
      tk.setSysLabelPosition("inputResultLabel",
        250* self.ratioX,65*self.ratioY )
      #//MARK: -englishKeyLeftNode.name="englishKeyLeftSprite"//YassunAdd;2026-0617;;
      #//MARK: -englishKeyRightNode.name="englishKeyRightSprite"//YassunAdd;2026-0617;;
      tk.setSysSpritePosition("englishKeyLeftSprite",
        32*self.ratioX, 30* self.ratioY )
      tk.setSysSpritePosition("englishKeyRightSprite",
        683* self.ratioX, 30*self.ratioY )
      #//MARK: -contactNodeA = makeCStr(firstNode.name!)
      #//MARK: -contactNodeB = makeCStr(secondNode.name!)
      #//MARK: -childNode.name = name
      #//MARK: -(py310) yassun@MacBookAir PeterJohn % grep "Node\!\.name" IntroScene.swift
      #//MARK: -settingIconNode!.name = "settingIcon"//YassunAdd;2026-0409;
      tk.setSysSpritePosition("settingIcon",
        840* self.ratioX, 360*self.ratioY )
      #//MARK: -kbIconNode!.name = "kbIcon"
      tk.setSysSpritePosition("kbIcon",
        40* self.ratioX, 210* self.ratioY )
      #//MARK: -gamePadIconNode!.name = "gamePadIconSprite"
      tk.setSysSpritePosition("gamePadIconSprite",
        50 * self.ratioX, 250* self.ratioY )
      #//MARK: -fourDirectionPadNode!.name = "fourDirectionPad"//YassunAdd;2026-0405;
      tk.setSysSpritePosition("fourDirectionPad",
        45* self.ratioX, 200* self.ratioY )
      tk.setSysSpriteSize("fourDirectionPad",
        170* self.ratioX, 170* self.ratioY )
      #//MARK: -touchPadNode!.name = "touchPad"
      tk.setSysSpriteSize("touchPad",
         170*self.ratioX, 170*self.ratioY )
      tk.setSysSpritePosition("touchPad",
        75*self.ratioX,25*self.ratioY )
      #//MARK: -touchPadLabelNode!.name = "touchPadLabel"
      ##tk.setSysSpriteScale("touchPad",fx*1.5,fy*3.5*(256/768) )
      tk.setSysLabelPosition("touchPadLabel",
        85*self.ratioX,190*self.ratioY )
      #//MARK: -touchPadRightNode!.name = "touchPadRight"
      ##tk.setSysSpriteScale("touchPadRight",fx*1.1,fy*3.5*(256/768) )
      tk.setSysSpriteSize("touchPadRight",
        170* self.ratioX, 170* self.ratioY )
      tk.setSysSpritePosition("touchPadRight",
        680* self.ratioX, 25*self.ratioY )
      #//MARK: -touchPadRightLabelNode!.name = "touchPadRightLabel"
      tk.setSysLabelPosition("touchPadRightLabel",
       690*self.ratioX,190*self.ratioY )
      #//MARK: -fourButtonMousePadNode!.name = "fourButtonMousePad"//YassunAdd;2026-0405;
      tk.setSysSpritePosition("fourButtonMousePad",
        700* self.ratioX, 200* self.ratioY )
      tk.setSysSpriteSize("fourButtonMousePad",
        180* self.ratioX, 180* self.ratioY )
  ####
  def initPortRait(self) :
    if self.scrWidth <= self.scrHeight : ##PortRait;
      self.initPortRait896()
  ####
  def initPortRait896(self) :
    if 1 == 1 :
      #//MARK: -(py310) yassun@MacBookAir PeterJohn % grep Node.name IntroScene.swift
      #//MARK: -if scnScene.rootNode.name != nil {
      #//MARK: -log("scnScene.rootNode.name;"+scnScene.rootNode.name!)
      #//MARK: -log("scnScene.rootNode.name is Nil.")
      #//MARK: -scnScene.rootNode.name = "scnSceneRootNode"
      #//MARK: -if scnScene.rootNode.name != nil {
      #//MARK: -log("scnScene.rootNode.name;"+scnScene.rootNode.name!)
      #//MARK: -log("scnScene.rootNode.name is Nil.")
      #//MARK: -omniLightNode.name = "omniLight"
      #//MARK: -ambientLightNode.name = "ambientLight"
      #//MARK: -threeDimNode.name = "ThreeDim"
      #//MARK: -cameraNode.name="camera"
      #//MARK: -tempNode.name = name2
      #//MARK: -canvasSpriteNode.name = "Canvas"
      tk.setSysSpriteSize("Canvas",
        414* self.ratioX, 300* self.ratioY )
      tk.setSysSpritePosition("Canvas",
        0.1 * self.ratioX,410*self.ratioY )
      #//MARK: -mainSpriteNode.name = "mainSprite"//YassunAdd;2026-0404;
      tk.setSysSpriteSize("mainSprite",
        414* self.ratioX, 45.54 * self.ratioY )
      tk.setSysSpritePosition("mainSprite",
        0.1* self.ratioX, 710*self.ratioY )
      #//MARK: -mainLabelNode.name = "mainLabel"//YassunAdd;2025-0930;;
      tk.setSysLabelPosition("mainLabel",
        0.1 * self.ratioX, 710*self.ratioY )
      #//MARK: -titleSpriteNode.name = "titleSprite"//YassunAdd;2026-0404;
      tk.setSysSpriteSize("titleSprite",
        433* self.ratioX, 200 * self.ratioY )
      tk.setSysSpritePosition("titleSprite",
        0.1* self.ratioX, 508*self.ratioY )
      #//MARK: -titleLabelNode.name = "titleLabel"//YassunChanged;2025-0930;
      tk.setSysLabelPosition("titleLabel",
       0.1* self.ratioX,700*self.ratioY )
      #//MARK: -inputPromptSpriteNode.name = "inputPromptSprite"//YassunAdd;2026-0916;
      tk.setSysSpriteSize("inputPromptSprite",
       433*self.ratioX, 40* self.ratioY )
      tk.setSysSpritePosition("inputPromptSprite",
        0.1 * self.ratioX, 80* self.ratioY )
      #//MARK: -inputPromptLabelNode.name = "inputPromptLabel"
      tk.setSysLabelPosition("inputPromptLabel",
        381.294 * self.ratioX, 80 * self.ratioY )
      #//MARK: -inputResultCursorSpriteNode.name = "inputResultCursorSprite"//YassunAdd;2026-0916;
      tk.setSysSpritePosition("inputResultCursorSprite",
        0.1* self.ratioX, 40*self.ratioY )
      #//MARK: -inputResultSpriteNode.name = "inputResultSprite"//YassunAdd;2026-0617;
      tk.setSysSpritePosition("inputResultSprite",
        0.1* self.ratioX, 40*self.ratioY )
      tk.setSysSpriteSize("inputResultSprite",
        433*self.ratioX, 40 * self.ratioY )
      #//MARK: -inputResultLabelNode.name = "inputResultLabel"//YassunAdd;2026-0617;
      tk.setSysLabelPosition("inputResultLabel",
        0.1* self.ratioX,85*self.ratioY )
      #//MARK: -englishKeyLeftNode.name="englishKeyLeftSprite"//YassunAdd;2026-0617;;
      #//MARK: -englishKeyRightNode.name="englishKeyRightSprite"//YassunAdd;2026-0617;;
      tk.setSysSpritePosition("englishKeyLeftSprite",
        0.1*self.ratioX, 120* self.ratioY )
      tk.setSysSpritePosition("englishKeyRightSprite",
        212* self.ratioX, 120*self.ratioY )
      #//MARK: -contactNodeA = makeCStr(firstNode.name!)
      #//MARK: -contactNodeB = makeCStr(secondNode.name!)
      #//MARK: -childNode.name = name
      #//MARK: -(py310) yassun@MacBookAir PeterJohn % grep "Node\!\.name" IntroScene.swift
      #//MARK: -settingIconNode!.name = "settingIcon"//YassunAdd;2026-0409;
      tk.setSysSpritePosition("settingIcon",
        360* self.ratioX, 790*self.ratioY )
      #//MARK: -kbIconNode!.name = "kbIcon"
      tk.setSysSpritePosition("kbIcon",
       0.1*self.ratioX, 230* self.ratioY )
      #//MARK: -gamePadIconNode!.name = "gamePadIconSprite"
      tk.setSysSpritePosition("gamePadIconSprite",
        360 * self.ratioX, 330* self.ratioY )
      #//MARK: -fourDirectionPadNode!.name = "fourDirectionPad"//YassunAdd;2026-0405;
      tk.setSysSpritePosition("fourDirectionPad",
        15*self.ratioX,230*self.ratioY )
      tk.setSysSpriteSize("fourDirectionPad",
        170* self.ratioX, 170* self.ratioY )
      #//MARK: -touchPadNode!.name = "touchPad"
      tk.setSysSpriteSize("touchPad",
         170*self.ratioX, 170*self.ratioY )
      tk.setSysSpritePosition("touchPad",
        5*self.ratioX,45*self.ratioY )
      #//MARK: -touchPadLabelNode!.name = "touchPadLabel"
      ##tk.setSysSpriteScale("touchPad",fx*1.5,fy*3.5*(256/768) )
      tk.setSysLabelPosition("touchPadLabel",
        10*self.ratioX,210*self.ratioY )
      #//MARK: -touchPadRightNode!.name = "touchPadRight"
      ##tk.setSysSpriteScale("touchPadRight",fx*1.1,fy*3.5*(256/768) )
      tk.setSysSpriteSize("touchPadRight",
        170* self.ratioX, 170* self.ratioY )
      tk.setSysSpritePosition("touchPadRight",
        240*self.ratioX, 45*self.ratioY )
      #//MARK: -touchPadRightLabelNode!.name = "touchPadRightLabel"
      tk.setSysLabelPosition("touchPadRightLabel",
       250*self.ratioX,210*self.ratioY )
      #//MARK: -fourButtonMousePadNode!.name = "fourButtonMousePad"//YassunAdd;2026-0405;
      tk.setSysSpritePosition("fourButtonMousePad",
        235*self.ratioX, 230* self.ratioY )
      tk.setSysSpriteSize("fourButtonMousePad",
        180* self.ratioX, 180* self.ratioY )
  ####
  def adjustSizePickerView(self,firstColumnJsonStr,secondColumnJsonStr ) :
    w = 200 * self.ratioX
    h = 175  * self.ratioY ##w,h;
    if self.scrWidth <= self.scrHeight : ##PortRait;
      cx = 100 * self.ratioX
      cy = 585 * self.ratioY ##centerX,centerY;
    if self.scrWidth > self.scrHeight : ##LandScape
      cx = 100 * self.ratioX
      cy = 285 * self.ratioY ##centerX,centerY;
    pv.createPickerView(
      firstColumnJsonStr,
      secondColumnJsonStr,
      w,h,
      cx,cy
      )
      ###0,128,128,255,20)##&fR,&fG,&fB,&fA,&fSize
  def showUIPickerView(self, pickerNumOfFirstColumnRows, pickerNumOfSecondColumnRows) :
      ####
    import pjPickerView as pv
    firstColumnList = [str(i) for i in range(self.one, pickerNumOfFirstColumnRows + 1)]
    secondColumnList = [str(i) for i in range(self.one, pickerNumOfSecondColumnRows + 1)]
    import json
    firstColumnJsonStr = json.dumps(firstColumnList, ensure_ascii=False, indent=2)
    secondColumnJsonStr = json.dumps(secondColumnList, ensure_ascii=False, indent=2)
    ####lse.print(f"firstColumnJsonStr;{firstColumnJsonStr}")
    ####lse.print(f"secondColumnJsonStr;{secondColumnJsonStr}")
    self.adjustSizePickerView(
      firstColumnJsonStr,
      secondColumnJsonStr
      ) ##YassunAdd;2026-0718;
    pv.setBackGroundColor(
      241,187,147,255)##SKColor(red: 241/255, green: 187/255, blue: 147/255, alpha: 1),//F1BB93(PaleOrange);;
    pv.setBorder(
      2.0,
      255,0,0,255)
    pv.addToSuperview()
  ####
  def showUIPickerViewChapter(self, pickerNumOfFirstColumnRows ) :
    ####
    pickerNumOfSecondColumnRows=0 ##YassunAdd;2026-0705;
    import pjPickerView as pv
    firstColumnList = [str(i) for i in range(self.zero, pickerNumOfFirstColumnRows + 1)]
    secondColumnList = [str(i) for i in range(self.one, pickerNumOfSecondColumnRows + 1)]
    import json
    firstColumnJsonStr = json.dumps(firstColumnList, ensure_ascii=False, indent=2)
    secondColumnJsonStr = json.dumps(secondColumnList, ensure_ascii=False, indent=2)
    ####lse.print(f"firstColumnJsonStr;{firstColumnJsonStr}")
    ####lse.print(f"secondColumnJsonStr;{secondColumnJsonStr}")
    self.adjustSizePickerView(
      firstColumnJsonStr,
      secondColumnJsonStr
      ) ##YassunAdd;2026-0718;
    pv.setBackGroundColor(
      241,187,147,255)##SKColor(red: 241/255, green: 187/255, blue: 147/255, alpha: 1),//F1BB93(PaleOrange);;
    pv.setBorder(
      2.0,
      255,0,0,255)
    pv.addToSuperview()
  ####
  def showUIPickerViewVerse(self, pickerNumOfFirstColumnRows, pickerNumOfSecondColumnRows) :
    ####
    import pjPickerView as pv
    firstColumnList = [str(i) for i in range(self.zero, pickerNumOfFirstColumnRows + 1)]
    secondColumnList = [str(i) for i in range(self.zero, pickerNumOfSecondColumnRows + 1)]
    import json
    firstColumnJsonStr = json.dumps(firstColumnList, ensure_ascii=False, indent=2)
    secondColumnJsonStr = json.dumps(secondColumnList, ensure_ascii=False, indent=2)
    ####lse.print(f"firstColumnJsonStr;{firstColumnJsonStr}")
    ####lse.print(f"secondColumnJsonStr;{secondColumnJsonStr}")
    self.adjustSizePickerView(
      firstColumnJsonStr,
      secondColumnJsonStr
      ) ##YassunAdd;2026-0718;
    pv.setBackGroundColor(
      241,187,147,255)##SKColor(red: 241/255, green: 187/255, blue: 147/255, alpha: 1),//F1BB93(PaleOrange);;
    pv.setBorder(
      2.0,
      255,0,0,255)
    pv.addToSuperview()
  ####
  def showUIButton(self,tag,title,x,y,w,h,radius,r,g,b,a,size) :
    tk.createUIButton(
      tag,title,## &tag,&cStrTitle,
      x, y, ##&fX, &fY,
      w, h, ##&fWidth,&fHeight,
      radius,##fRadius,
      r,g,b,a,##&fR,&fG,&fB,&fA,
      size)##&fSize;;
    tk.setUIButtonBackGroundColor(
      tag,title,
      0,128,128,255) #Turquoise??
    tk.setUIButtonBorder(
      tag,title,
      2.0,
      0,0,255,255)
  ####
  def adjustSizeUIButton(self,tag,title) :
    w = 80 * self.ratioX
    h = 50 * self.ratioY ##, CommandEndOccursNotTupleError;##&fWidth,&fHeight,
    x = 100
    y = 100
    if self.scrWidth <= self.scrHeight : ##PortRait;
      y = 560 * self.ratioY ##, CommandEndOccursNotTupleError##&fX, &fY,
      if tag == self.tagSave :
        x = 300 * self.ratioX
      elif tag == self.tagCancel :
        x = 200 * self.ratioX
    elif self.scrWidth > self.scrHeight : ##LandScape
      y = 260 * self.ratioY ##, CommandEndOccursNotTupleError##&fX, &fY,
      if tag == self.tagSave :
        x = 300 * self.ratioX
      elif tag == self.tagCancel :
        x = 200 * self.ratioX
    self.showUIButton(
      tag,title,x,y,w,h,
      10,##fRadius,
      0,255,0,255,##&fR,&fG,&fB,&fA,
      20)##&fSize;;
  ####
  def showUIButtonSave(self) :
    self.uiButtonSave = "Save"
    self.tagSave = 1
    self.adjustSizeUIButton(self.tagSave, self.uiButtonSave)
    return
    ####
    ##
    x = 300 * self.ratioX
    y = 560 * self.ratioY
    w = 80 * self.ratioX
    h = 50 * self.ratioY
    self.showUIButton(
      self.tagSave, self.uiButtonSave,
      x, y,
      w, h,
      10,##fRadius,
      0,255,0,255,##&fR,&fG,&fB,&fA,
      20)##&fSize;;
  ####
  def showUIButtonCancel(self) :
    self.uiButtonCancel = "Cancel"
    self.tagCancel = 3
    self.adjustSizeUIButton(self.tagCancel,self.uiButtonCancel)
    return
    ####
    x = 200 * self.ratioX
    y = 560 * self.ratioY
    w = 80 * self.ratioX
    h = 50 * self.ratioY
    self.showUIButton(
      self.tagCancel,self.uiButtonCancel,
      x, y,
      w, h,
      10,##fRadius,
      0,255,0,255,##&fR,&fG,&fB,&fA,
      20)##&fSize;;
  ####
  def clickUIButton(self, eventUIButtonTag) : ##YassunAdd;2026-0617;
    ####lse.print(f"eventUIButtonTag;{eventUIButtonTag}")
    if eventUIButtonTag == self.tagSave :
      if self.settingMode == self.settingWeekAndDay :
        selectedWeekRow = pv.getSelectedRowInComponent(1-1)
        selectedDayRow = pv.getSelectedRowInComponent(2-1)
        ##lse.print(f"week,day;{selectedWeekRow, selectedDayRow }")
        self.week = selectedWeekRow + 1 ##YassunAdd;2026-0630;
        self.day = selectedDayRow + 1 ##YassunAdd;2026-0630;
        self.saveWeek()
        self.saveDay()
        self.chapter=0 ##YassunAdd;2026-0814;
        self.saveChapter() ##YassunAdd;2026-0814;
        self.verseStr="0" ##YassunAdd;2026-0814;
        self.saveVerse() ##YassunAdd;2026-0814;
      elif self.settingMode == self.settingChapter :
        selectedChapterRow = pv.getSelectedRowInComponent(1-1)
        self.chapter = selectedChapterRow ##FromZero;YassunAdd;2026-0704;
        self.saveChapter()
        self.verseStr="0" ##YassunAdd;2026-0814;
        self.saveVerse() ##YassunAdd;2026-0814;
      elif self.settingMode == self.settingVerse :
        selectedBeginVerseRow = pv.getSelectedRowInComponent(1-1)
        selectedEndVerseRow = pv.getSelectedRowInComponent(2-1)
        beginVerseNumber = selectedBeginVerseRow ##FromZero;YassunAdd;2026-0704;
        endVerseNumber = selectedEndVerseRow ##FromZero;YassunAdd;2026-0704;
        if beginVerseNumber > endVerseNumber :
          tk.updateMainLabel(f"beginVerseNumber Needs to be Smaller Than or Equal to endVerseNumber.")
          return
        ####
        if beginVerseNumber == 0 or endVerseNumber == 0 :
          self.verseStr = "0"
        else :
          self.verseStr = str(beginVerseNumber) + "-" + str(endVerseNumber)
        self.saveVerse()
      ####
      pv.removeFromSuperview()
      tk.removeUIButtonFromSuperview(1,self.uiButtonSave)
      tk.removeUIButtonFromSuperview(3,self.uiButtonCancel)
      return
    if eventUIButtonTag == self.tagCancel :
      pv.removeFromSuperview()
      tk.removeUIButtonFromSuperview(1,self.uiButtonSave)
      tk.removeUIButtonFromSuperview(3,self.uiButtonCancel)
      return
    ####
    if eventUIButtonTag == self.tagWeekAndDay :
      self.opeWeekAndDay()
    elif eventUIButtonTag == self.tagChapter :
      self.opeChapter()
    elif eventUIButtonTag == self.tagVerse :
      self.opeVerse()
    elif eventUIButtonTag == self.tagChapters :
      self.ope = "CHAPTERS"
    elif eventUIButtonTag == self.tagPlay :
      self.ope = "PLAY"
    elif eventUIButtonTag == self.tagStop :
      self.ope = "STOP"
    elif eventUIButtonTag == self.tagResume :
      self.ope = "RESUME"
    elif eventUIButtonTag == self.tagPause :
      self.ope = "PAUSE"
  ####
  def opeWeekAndDay(self) :
    self.ope = "WEEK"
    self.settingMode = self.settingWeekAndDay
    self.loadWeek()
    self.loadDay()
    ####
    self.showUIPickerView(52,6)
    self.showUIButtonCancel()
    self.showUIButtonSave()
    import pjPickerView as pv
    pv.selectRowInComponent(self.week-1,0,
      1 ##animated;YassunAdd;2026-0629;
    )
    pv.selectRowInComponent(self.day-1,1,
      1 ##animated;YassunAdd;2026-0629;
    )
  ####
  def opeChapter(self) :
    self.ope = "CHAPTER"
    ####
    self.settingMode = self.settingChapter
    self.prepareDay() ##get maxChapterNumber;
    ####
    self.showUIPickerViewChapter(self.maxChapterNumber) ##YassunAdd;2026-0704;
    self.showUIButtonCancel()
    self.showUIButtonSave()
    import pjPickerView as pv
    self.loadChapter()
    ##if self.chapter == 0 :
    pv.selectRowInComponent(
      1+self.chapter-1,1-1, ##YassunAdd;2026-0704;
      1 ##animated;
    )
  ####
  def opeVerse(self) :
    self.ope = "VERSE"
    self.settingMode = self.settingVerse
    self.prepareDay() ##get maxChapterNumber;
    self.currentChapterNumber = self.chapter
    self.loadCurrentChapter()
    ##self.verseSetSign = f"VERSE SET ( 1-{str(self.maxVerseNumber)} or 'Zero' ) "
    ####
    self.showUIPickerViewVerse(self.maxVerseNumber,self.maxVerseNumber)
    self.showUIButtonCancel()
    self.showUIButtonSave()
    import pjPickerView as pv
    self.loadVerse()
    if self.verseStr == "0" :
      pv.selectRowInComponent(
        1-1,1-1, ##YassunAdd;2026-0704;
        1 ##animated;
      )
      pv.selectRowInComponent(
        1-1,2-1, ##YassunAdd;2026-0704;
        1 ##animated;
      )
    elif "-" in self.verseStr : ##YassunAdd;2026-0422;
      verseNumberList = self.verseStr.split("-")
      beginVerseNumber = int( verseNumberList[0])
      endVerseNumber = int( verseNumberList[1])
      pv.selectRowInComponent(
        1+beginVerseNumber-1,1-1, ##YassunAdd;2026-0704;
        1 ##animated;
      )
      pv.selectRowInComponent(
        1+endVerseNumber-1,2-1, ##YassunAdd;2026-0704;
        1 ##animated;
      )
  
  ####
  def keyPress(self, eventKeySym):
    ####tk.updateMainLabel("eventKeySym:" + eventKeySym)
    self.eventKeySym = eventKeySym
  ####
  def button(self, eventNum):
    ####tk.updateMainLabel("eventNum:" + str(eventNum))
    self.eventNum = eventNum
    if self.eventNum == 1 :
       self.initGame()
  ####
  def motion(self, eventX, eventY):
    ##tk.updateMainLabel("(eventX,eventY):("+ str(eventX) + "," + str(eventY) + ")" )
    self.eventX = eventX
    self.eventY = eventY
  ####
  def motionRight(self, evRightX, evRightY):
    ##tk.updateMainLabel("(evRightX,evRightY):("+ str(evRightX) + "," + str(evRightY) + ")" )
    self.evRightX = evRightX
    self.evRightY = evRightY
  ####
  def motionCanvas(self, evCanvasX, evCanvasY):
    ####tk.updateMainLabel("(evCanvasX,evCanvasY):(" + str(evCanvasX) + "," + str(evCanvasY) + ")" )
    self.evCanvasX = evCanvasX
    self.evCanvasY = evCanvasY
  #### WEEK;
  def saveWeek(self) :
    import os
    dirName = os.path.dirname(self.weekFile) ##Avoid(FileNotFound);EvenIf"w"mode,if there'sNot directory,causes FileNoeFound(ErrNo2);
    os.makedirs(dirName, exist_ok=True)
    with open(self.weekFile, mode="w") as f :
      numStr = str( self.week )
      f.write( numStr )
  ####
  def loadWeek(self) :
    with open(self.weekFile, mode="r") as f :
      numStr = f.read()
      self.week = int( numStr )
  #### DAY;
  def saveDay(self) :
    import os
    dirName = os.path.dirname(self.dayFile) ##Avoid(FileNotFound);EvenIf"w"mode,if there'sNot directory,causes FileNoeFound(ErrNo2);
    os.makedirs(dirName, exist_ok=True)
    with open(self.dayFile, mode="w") as f :
      numStr = str( self.day )
      f.write( numStr )
  ####
  def loadDay(self) :
    with open(self.dayFile, mode="r") as f :
      numStr = f.read()
      self.day = int( numStr )
  #### CHAPTER;
  def saveChapter(self) :
    import os
    dirName = os.path.dirname(self.chapterFile) ##Avoid(FileNotFound);EvenIf"w"mode,if there'sNot directory,causes FileNoeFound(ErrNo2);
    os.makedirs(dirName, exist_ok=True)
    with open(self.chapterFile, mode="w") as f :
      numStr = str( self.chapter )
      f.write( numStr )
  ####
  def loadChapter(self) :
    with open(self.chapterFile, mode="r") as f :
      numStr = f.read()
      if numStr == "" : ##YassunAdd;2026-0704;
        self.chapter = 0
      else :
        self.chapter = int( numStr )
  ####
  def saveChapterStr(self) :
    import os
    dirName = os.path.dirname(self.chapterStrFile)
    os.makedirs(dirName, exist_ok=True)
    with open(self.chapterStrFile, mode="w") as f :
      f.write( self.chapterStr )
  ####
  def loadChapterStr(self) :
    with open(self.chapterStrFile, mode="r") as f :
      self.chapterStr = f.read()
  #### VERSE;
  def saveVerse(self) :
    import os
    dirName = os.path.dirname(self.verseFile) ##Avoid(FileNotFound);EvenIf"w"mode,if there'sNot directory,causes FileNoeFound(ErrNo2);
    os.makedirs(dirName, exist_ok=True)
    with open(self.verseFile, mode="w") as f :
      f.write( self.verseStr )
  ####
  def loadVerse(self) :
    with open(self.verseFile, mode="r") as f :
      self.verseStr = f.read()
  ####
  def gameLoop(self) :
    try :
      self.gameLoopDetail()
    except Exception as e :
      tk.setSysLabelFontSize("titleLabel",20)
      tk.setSysLabelFontColor("titleLabel",255,100,100,255) ##;SoftRED;
      lse.printExc(e)
      tk.stopTkTimer()
  ####
  def gameLoopDetail(self) :
    #### "PLAY"
    if self.isOnePlayFinished == 1 and self.ope == "PLAY" :
      self.currentChapterNumber = 0 ##YassunAdd;2026-0422;
      self.currentVerseNumber = 0 ##YassunAdd;2026-0422;
      import pjSpeech as sp
      if sp.isSpeechSyntheSpeaking() == -1 :
        if self.chapter == 0 :
          self.isOnePlayFinished = -1
          self.play()
          return
      if self.chapter != 0 and self.verseStr == "0" :
          chapterNumber = int(self.chapter)
          self.isOnePlayFinished = -1
          self.playChapterOnlyOne(chapterNumber)
          return
      if self.chapter != 0 and self.verseStr != "0" :
        chapterNumber = int(self.chapter)
        if not "-" in self.verseStr : ##YassunAdd;2026-0422;
          verseNumber = int( self.verseStr )
          self.playVerseOnlyOne(chapterNumber,verseNumber) ##YassunAdd;2026-0423;
          return
        elif "-" in self.verseStr : ##YassunAdd;2026-0422;
          verseNumberList = self.verseStr.split("-")
          beginVerseNumber = int( verseNumberList[0])
          endVerseNumber = int( verseNumberList[1])
          ####self.currentVerseNumber = beginVerseNumber ##YassunCommentOut;2026-0613;
          ##self.isOnePlayFinished = -1 ##YassunCommentOut;2026-0613;
          self.playVerseFromTo(chapterNumber,beginVerseNumber,endVerseNumber)
          return
    elif self.isOnePlayFinished == -1 and self.ope == "PLAY" :
      import pjSpeech as sp
      if sp.isSpeechSyntheSpeaking() == -1 :
        if self.chapter == 0 :
          self.play()
          return
      if self.chapter != 0 and self.verseStr == "0" :
          chapterNumber = int(self.chapter)
          self.playChapterOnlyOne(chapterNumber)
          return
      if self.chapter != 0 and self.verseStr != "0" :
        chapterNumber = int(self.chapter)
        if not "-" in self.verseStr : ##YassunAdd;2026-0422;
          verseNumber = int( self.verseStr )
          self.playVerseOnlyOne(chapterNumber,verseNumber) ##YassunAdd;2026-0423;
          return
        elif "-" in self.verseStr : ##YassunAdd;2026-0422;
          verseNumberList = self.verseStr.split("-")
          beginVerseNumber = int( verseNumberList[0])
          endVerseNumber = int( verseNumberList[1])
          ####self.currentVerseNumber = beginVerseNumber ##YassunAdd;2026-0524;WhilePlaying;So This is Not Bug(beginVerseNumber has Already Been Set );
          self.playVerseFromTo(chapterNumber,beginVerseNumber,endVerseNumber)
          return
    elif self.ope == "PAUSE" :
      import pjSpeech as sp
      if sp.isSpeechSyntheSpeaking() == 1 :
        sp.speechSynthePauseSpeaking()
        self.ope = ""
        return
    elif self.ope == "RESUME" :
      import pjSpeech as sp
      if sp.isSpeechSynthePaused() == 1 :
        sp.speechSyntheContinueSpeaking()
        ####self.ope = ""
        self.ope = "PLAY" ##YassunAdd;2026-0516;
        return
    elif self.ope == "STOP" :
      import pjSpeech as sp
      if sp.isSpeechSyntheSpeaking() == 1 :
        sp.speechSyntheStopSpeaking()
        self.currentChapterNumber = 0 ##YassunAdd;2026-0423;
        self.currentVerseNumber = 0 ##YassunAdd;2026-0423;
        self.ope = ""
        return
    elif self.ope == "CHAPTERS" :
      self.hideHTML() ##YassunAdd;2026-0524;
      self.prepareDay()
      s = ""
      for i in range(1, self.maxChapterNumber+1) :
        chapter=self.fileNameList[i-1].replace(".txt","")
        if self.lang == "ja-JP" : ##YassunAdd;2026-0507;
          tmpStr = chapter
          chapter = self.replaceBookName(tmpStr)
        s += f"{i},{chapter}" + "\n" ##YassunAdd;2026-0430;SingleBackSlash;;
      ####
      tk.updateMainLabel("CHAPTERS")
      tk.title( s )
      return
    ####elif self.ope != "" :
    ####  self.disp += self.ope
    ####  self.ope = ""
    import pjSpeech as sp
    if sp.isSpeechSyntheSpeaking() == -1 :
      self.show()

  ####
  def makeOnePlayFinished(self) :
    self.isOnePlayFinished = 1 ##YassunAdd;2026-0422;
    ####tk.updateMainLabel("Speech Finished") ##2026-0529;AVAudioSession didFinished() mightNot be Called;
  ####
  def play(self) :
    ####
    import pjSpeech as sp
    if sp.isSpeechSyntheSpeaking() == 1 :
      return
    ####
    self.prepareDay() ##YassunAdd;2026-0422;
    ####
    if self.currentChapterNumber > self.maxChapterNumber :
      self.makeOnePlayFinished() ##YassunAdd;2026-0529;
      self.ope = ""
      return
      ####self.currentChapterNumber = 0 ##AutoRepeat;
    ####
    if self.currentChapterNumber == 0 :
      self.currentChapterNumber += 1
      self.loadCurrentChapter()
    else :
      if self.currentVerseNumber > self.maxVerseNumber :
        self.currentChapterNumber += 1
        self.currentVerseNumber = 0 ##YassunAdd;2026-0424;
        if self.currentChapterNumber <= self.maxChapterNumber : ##YassunAdd;2026-0425;
          self.loadCurrentChapter() ##Line951;
        else :
          self.makeOnePlayFinished() ##YassunAdd;2026-0529;
          self.ope = ""
          return
    ####
    if self.currentVerseNumber == 0 :
      self.speechBookTitleChapter()
      self.currentVerseNumber += 1
      return
    ####
    ####if self.currentVerseNumber <= self.maxVerseNumber :
    if self.currentVerseNumber <= self.maxVerseNumber :
      self.speechAndDispVerse() ##YassunAdd;2026-0524;
      self.currentVerseNumber += 1
  ####
  def speechAndDispVerse(self) : ##YassunAdd;2026-0524;
    if 1 == 1 :
      line = self.verseList[ self.currentVerseNumber - 1 ]
      ##lse.print(f"line;{line}")
      lineList = line.split(". ", 1)
      self.verseNumber = lineList[0]
      self.verseScripture = lineList[1]
      ####
      if self.biLinLang != self.lang :
        biLinLine = self.verseBiLinList[ self.currentVerseNumber - 1 ]
        if ". " in biLinLine :
          biLinLineList = biLinLine.split(". ", 1)
        elif "." in biLinLine : ##YassunAdd;2026-0528;Exodus36:12;
          tmp = biLinLine
          biLinLine=tmp.replace(".", ". ", 1)
          biLinLineList = biLinLine.split(". ", 1)
        verseJa =biLinLineList[1]
      else :
        verseJa = ""
      ####
      self.speech(self.verseScripture) ##YassunAdd;2026-0430;
      chapterVerse=f"{self.bookTitleChapter}:{self.verseNumber}"
      verseEn=self.verseScripture
      ####self.dispSpeech = chapterVerse + "\n" + verseEn ##YassunCommentOut;2026-0524;
      ####tk.title(self.dispSpeech) ##YassunCommentOut;2026-0524;
      self.createHTML(chapterVerse,verseEn,verseJa) ##YassunAdd;2026-0524;
      self.showHTML() ##YassunAdd;2026-0524;
  ###
  def showHTML(self) :
    destDir=lse.sandBoxProjDirPath
    destFileName = "bilingual.html"
    destAbsPath = destDir + "/" + destFileName
    import pjWebView as wv
    wv.createWebView()
    ####wv.setBackGroundColor(0,0,0,0) ##UIColor.clear;YassunAdd;2026-0524;
    wv.setBackGroundColor(200,250,200,255) ##LightGray;YassunAdd;2026-0524;
    wv.setURL("file://" + destAbsPath)
    x,y = tk.getSysSpritePositionList("mainSprite")
    w, h = tk.getSysSpriteSizeList("titleSprite")
    w2,h2 = tk.getSysSpriteSizeList("touchPad")
    ##lse.print(f"x,y,w,h;{x,y,w,h}")
    if self.scrWidth <= self.scrHeight : ##PortRait;
      wv.setFrame(x,self.scrHeight-y,w,438*self.ratioY) #YassunAdd;2026-0824;
      ##wv.setFrame(x,self.scrHeight-y,w,h+1.27*h2) #YassunAdd;2026-0524;
    elif self.scrWidth > self.scrHeight : ##LandScape
      wv.setFrame(x,self.scrHeight-y,w,h) #YassunAdd;2026-0524;
    wv.addToSuperview()
  ###
  def hideHTML(self) :
    import pjWebView as wv
    wv.removeFromSuperview()
  ####
  def speech(self, text) : ##YassunAdd;2026-0430;
    self.volume = sp.getSpeechVolume()
    self.rate = sp.getSpeechRate()
    self.pitch = sp.getSpeechPitch()
    self.lang = sp.getSpeechLanguage()
    if self.lang == "en-US" :
      sp.speechSyntheSpeakUtteranceWithVoiceID(text,
        "com.apple.ttsbundle.siri_Nicky_en-US_compact",
        ##"com.apple.ttsbundle.siri_Aaron_en-US_compact",
        ##"com.apple.voice.compact.en-US.Samantha",
        self.volume, self.rate, self.pitch )
    elif self.lang == "ja-JP" :
      sp.speechSyntheSpeakUtteranceWithVoiceID(text,
        "com.apple.ttsbundle.siri_O-ren_ja-JP_compact",
        ##"com.apple.ttsbundle.siri_Hattori_ja-JP_compact",
        ##"com.apple.voice.compact.ja-JP.Kyoko",
        self.volume, self.rate, self.pitch )
  ####
  def speechBookTitleChapter(self) :
    tmp = self.bookTitleChapter
    if tmp.startswith("1st") :
      tmp2 = tmp.replace("1st", "First ")
    elif tmp.startswith("2nd") :
      tmp2 = tmp.replace("2nd", "Second ")
    elif tmp.startswith("3rd") :
      tmp2 = tmp.replace("3rd", "Third ")
    else :
      tmp2 = tmp
    ####sp.speechSyntheSpeakUtterance( tmp2,
    ####    self.lang, self.volume, self.rate, self.pitch )
    self.speech(tmp2) ##YassunAdd;2026-0430;
    ##self.dispSpeech = self.bookTitleChapter ##YassunCommentOut;2026-0524;
    ##tk.title(self.dispSpeech) ##YassunCommentOut;2026-0524;
  ####
  def playChapterOnlyOne(self,chapterNumber) :
    ####
    import pjSpeech as sp
    if sp.isSpeechSyntheSpeaking() == 1 :
      return
    ####
    self.prepareDay() ##YassunAdd;2026-0422;
    self.currentChapterNumber = chapterNumber ##YassunAdd;2026-0422;
    self.loadCurrentChapter()
    if self.currentVerseNumber == 0 :
      self.speechBookTitleChapter()
      self.currentVerseNumber += 1
      return
    ####
    if self.currentVerseNumber <= self.maxVerseNumber :
      self.speechAndDispVerse()
      self.currentVerseNumber += 1
    else :
      self.makeOnePlayFinished() ##YassunAdd;2026-0529;
      self.ope = ""
  ####
  def playVerseOnlyOne(self,chapterNumber,verseNumber) :
    ####
    import pjSpeech as sp
    if sp.isSpeechSyntheSpeaking() == 1 :
      return
    ####
    self.prepareDay() ##YassunAdd;2026-0422;
    self.currentChapterNumber = self.chapter ##YassunAdd;2026-0422;
    self.loadCurrentChapter()
    self.currentVerseNumber = int(self.verseStr) ##YassunAdd;2026-0422;
    self.maxVerseNumber = len( self.verseList ) ##YassunAdd;2026-0422;
    ####
    if self.currentVerseNumber <= self.maxVerseNumber :
      self.speechAndDispVerse() ##YassunAdd;2026-0524;
      self.currentVerseNumber = self.maxVerseNumber + 1
      self.makeOnePlayFinished() ##YassunAdd;2026-0529;
      self.ope = ""
  ####
  def playVerseFromTo(self,chapterNumber,beginVerseNumber,endVerseNumber ) : ##YassunAdd;2026-0613;
    ####
    import pjSpeech as sp
    if sp.isSpeechSyntheSpeaking() == 1 :
      return
    ####
    self.prepareDay() ##YassunAdd;2026-0422;
    self.currentChapterNumber = chapterNumber ##YassunAdd;2026-0423;
    self.loadCurrentChapter()
    ####
    if self.isOnePlayFinished == 1 :
      self.isOnePlayFinished = -1 ##YassunAdd;2026-0613;
      self.currentVerseNumber = beginVerseNumber ##YassunAdd;2026-0613;
    ####
    ##if self.currentVerseNumber <= endVerseNumber :
    if self.currentVerseNumber >= beginVerseNumber and self.currentVerseNumber <= endVerseNumber : ##YassunAdd;2026-0613;
      self.speechAndDispVerse() ##YassunAdd;2026-0524;
      self.currentVerseNumber += 1
    else :
      self.makeOnePlayFinished() ##YassunAdd;2026-0529;
      self.ope = ""
  ####
  def prepareDay(self) :
    ##self.weekPath="Week02"
    self.weekPath=f"Week{self.week:02}"
    ####self.dayPath="Day0420"
    ####self.dayPath="Day2" ##YassunAdd;2026-0421;
    self.dayPath=f"Day{self.day}"
    ####self.destDirPath=lse.sandBoxProjDirPath
    ####self.dirPath=self.destDirPath+"/"+self.weekPath+"/"+self.dayPath
    ##self.hb365daysPath=lse.bundlePyResPath + "/holyBible365DaysESV-resources/HolyBible365Days"
    self.lang = sp.getSpeechLanguage() ##YassunAdd;2026-0501;
    self.hb365daysPath=lse.bundlePyResPath + "/holyBible365DaysESV-resources/HolyBible365Days/" + self.lang ##YassunAdd;2026-0501;
    self.dirPath=self.hb365daysPath+"/"+self.weekPath+"/"+self.dayPath
    self.biLinLang = sp.getBiLingualSecondLanguage() ##YassunAdd;2026-0524;
    ####lse.print(f"biLinLang;{self.biLinLang}")
    self.hb365daysBiLinPath=lse.bundlePyResPath + "/holyBible365DaysESV-resources/HolyBible365Days/" + self.biLinLang ##YassunAdd;2026-0524;
    self.dirBiLinPath=self.hb365daysBiLinPath+"/"+self.weekPath+"/"+self.dayPath
    ####
    self.fileNameList=sorted(os.listdir(self.dirPath) )
    self.maxChapterNumber=len(self.fileNameList)
    ####self.currentChapterNumber=0 ##AvoidDestroying(self.currentChapterNumber);YassunAdd;2026-0422;
  ####
  def loadCurrentChapter(self) :
    if self.currentChapterNumber < 1 :
      return
    ####
    s = ""
    try :
      s = self.fileNameList[self.currentChapterNumber-1]
    except Exception as e :
      lse.printExc( e )
      lse.print( f"currentChapterNumber;{self.currentChapterNumber}" )
    if s == "" :
      return
    self.filePath=self.dirPath + "/" + s
    self.fileBiLinPath=self.dirBiLinPath + "/" + s ##YassunAdd;2026-0524;
    s2 = s.replace(".txt","")
    if s2[-2] != "0":
      self.bookTitleChapter = s2
    else :
      temp=s2[:-2]+" "+s2[-1:]
      self.bookTitleChapter= temp
    ####
    if self.lang == "ja-JP" : ##YassunAdd;2026-0507;
      tmpStr = self.bookTitleChapter
      self.bookTitleChapter = self.replaceBookName(tmpStr)
    ####
    with open(self.filePath, 'r', encoding='utf-8') as f:
      ####self.verseList = [line.strip() for line in f.readlines()]
      tmpList = []
      for line in f.readlines() :
        tmpStr = line.strip()
        if tmpStr != "" : ##YassunAdd;2026-0507;AvoidEmptyLine;
          tmpList.append( tmpStr )
      #####
      self.verseList = tmpList
    ####
    ####self.currentVerseNumber = 0 ##AvoidDestroying(self.currentVerseNumber);YassunAdd;2026-0422;
    self.maxVerseNumber = len( self.verseList )
    ####
    if self.biLinLang == self.lang :
      return
    with open(self.fileBiLinPath, 'r', encoding='utf-8') as f:
      tmpList = []
      for line in f.readlines() :
        tmpStr = line.strip()
        if tmpStr != "" : ##YassunAdd;2026-0507;AvoidEmptyLine;
          tmpList.append( tmpStr )
      #####
      self.verseBiLinList = tmpList
    ####
  ####
  def createHTML(self,chapterVerse,verseEn,verseJa) :
    destDir=lse.sandBoxProjDirPath
    destFileName = "bilingual.html"
    destAbsPath = destDir + "/" + destFileName
    with open(destAbsPath, mode='w', encoding='utf-8' ) as f:
      f.write('<html lang="ja">')
      f.write('<head>')
      f.write('<meta charset="UTF-8">')
      f.write('<meta name="viewport" content="width=device-width, initial-scale=1.0">')
      f.write('<meta http-equiv="X-UA-Compatible" content="ie=edge">')
      f.write('<title>table</title>')
      f.write('<style media="screen">')
      ##
      f.write('.equal-table. th,td{')
      f.write('border:1px #333 solid; /* Add Border */')
      f.write('}')
      ##
      f.write('.equal-table{')
      f.write('width: 100%;')
      f.write('table-layout: fixed;')
      ##f.write('border-collapse: collapse;')
      f.write('}')
      ##
      f.write('.top-left {')
      f.write('text-align: left;')
      f.write('vertical-align: top;')
      f.write('}')
      ##
      f.write('</style>')
      f.write('</head>')
      f.write('<body>')
      f.write('<table style="font-size: 20px;" class="equal-table">')
      f.write('<tr>')
      f.write('<td colspan="2" bgcolor="#FFFF00" class="top-left">') ##Yellow;
      f.write('<b>'+chapterVerse+'</b>')
      f.write('</td>')
      f.write('</tr>')
      f.write('<tr>')
      if self.biLinLang != self.lang :
        f.write('<td bgcolor="#66FFFF" class="top-left">') ##LightBlue;
        f.write(verseEn)
        f.write('</td>')
        ##f.write('<td bgcolor="#66FFFF" sdval="1" sdnum="1041;" class="top-left">')
        f.write('<td bgcolor="#66FFFF" class="top-left">')
        f.write(verseJa)
        f.write('</td>')
      else :
        f.write('<td colspan="2" bgcolor="#66FFFF" class="top-left">') ##LightBlue;
        f.write(verseEn)
        f.write('</td>')
      f.write('</tr>')
      ####
      f.write('</table>')
      f.write('</body>')
      f.write('</html>')
  ####
  def getNumber(self, numStr) :
    if type(numStr) is str :
      if "." in numStr :
        number = float(numStr)
      else :
        number = int(numStr)
    elif type(numStr) is int or type(numStr) is float :
      number = numStr
    return number
  #####
  def getFormatDot12G(self, number) :
    ## Formatting;;
    significantDigits = f"{number:.12g}"
    significantDigits = self.getNumber(significantDigits) ##YassunAdd;2026-0409;
    return significantDigits
  #####
  def show(self) :
    ####f = self.taxRateSetSign + self.taxRateSign
    f = self.weekSetSign
    f += self.daySetSign
    f += self.chapterSetSign
    f += self.verseSetSign
    taxRateSetSignRight = "" ##YassunAdd;2026-0529;
    if f != "" : ##YassunAdd;2026-0529;
      taxRateSetSignRight = f"{f: >14}"
    ####
    if self.dispSpeech != "" :
      tk.title(self.dispSpeech)
      return
    ####
    if self.dispError != "" :
      tk.title(self.dispError)
      return
    ####
    f = self.opeSign
    opeSignRight = f"{f: >14}"
    #####
    f = self.disp
    dispRight = f"{f: >14}"
    ####
    ####firstLine = self.AcModeSign + self.gtMemorySign + self.indepMemorySign + self.KonstantCalcModeSign + taxRateSetSignRight
    ####if self.isOnePlayFinished == 1 :
    ####  tk.updateMainLabel("Speech Finished") ##YassunAdd;2026-0529;
    firstLine = self.AcModeSign + taxRateSetSignRight
    if firstLine != "" : ##YassunAdd;2026-0529;
      tk.updateMainLabel(firstLine )
    ##tk.title(firstLine + "\\n" + opeSignRight + "\\n" + dispRight )
    tk.title(opeSignRight + "\n" + dispRight ) ##YassunAdd;2026-0430;SingleBackSlash;;
####
bp=pjBoilerPlate()

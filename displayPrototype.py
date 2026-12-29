#screenshot 1
"""
def display(screen):
  for line in screen:
    print(line)

defaultScreen = [
  "________________________________",
  "| info...                      |",
  "________________________________",
  "|                              |",
  "|                              |",
  "|                              |",
  "|                              |",
  "|                              |",
  "________________________________"
]

display(defaultScreen)
"""

def display(screen):
  for line in screen:
    print(line)

#"location" describes the index of the first line and first horizonal position of where the "contentToOverlay" will be overlaid on the screen in the format [first line index, first horizontal position index]
def overlay(screen, contentToOverlay, location):
  firstLineIndex = location[0]
  firstHorizonalPositionIndex = location[1]
  numOfLinesInContentToOverlay = len(contentToOverlay)
  newScreen = []
  CurrentIndexOfLineToOverlay = 0
  for lineNum, line in enumerate(screen):
    #if line is within the range of needing to overlay
    if lineNum >= firstLineIndex and lineNum < firstLineIndex + numOfLinesInContentToOverlay:
      numOfCharactersInCurrentLineOfContentToOverlay = len(contentToOverlay[CurrentIndexOfLineToOverlay])
      newLine = []
      CurrentIndexOfCharacterToOverlay = 0
      for horizontalPosition, character in enumerate(line):
        #if horizontalPosition is within the range of needing to overlay, append the overlay to the line being constructed. otherwise append the the current character
        if horizontalPosition >= firstHorizonalPositionIndex and horizontalPosition < firstHorizonalPositionIndex + numOfCharactersInCurrentLineOfContentToOverlay:
          currentCharacterToOverlay = contentToOverlay[CurrentIndexOfLineToOverlay][CurrentIndexOfCharacterToOverlay]
          newLine.append(currentCharacterToOverlay)
          CurrentIndexOfCharacterToOverlay += 1        
        else:
          newLine.append(character)
      newScreen.append("".join(newLine))
      CurrentIndexOfLineToOverlay += 1
    else:
      newScreen.append(line)
  return newScreen

defaultScreen = [
  "________________________________",
  "| info...                      |",
  "________________________________",
  "|                              |",
  "|                              |",
  "|                              |",
  "|                              |",
  "|                              |",
  "________________________________"
]

overlayMe = [
  "this has been overlaid",
  "...",
  "..."
]

whereToOverlay = [4,2]

overlaidScreen = overlay(defaultScreen, overlayMe, whereToOverlay)
display(overlaidScreen)
import random

def display(map):
  for location in map:
    print(location)

def generateMap():
  numOfFloors = 15
  floors = []
  chestFloor = random.randint(5,8)
  enemyProbability = 0.8
  unknownProbability = 0.4
  shopProbability = 0.1
  campfireProbability = 0.1
  eliteProbability = 0.1
  totalProbability = enemyProbability + unknownProbability + shopProbability + campfireProbability + eliteProbability
  for floor in range(numOfFloors):
    if floor == 0:
      floors.append("enemy")
    elif floor == chestFloor:
      floors.append("chest")
    elif floor == numOfFloors - 2:
      floors.append("campfire")
    elif floor == numOfFloors - 1:
      floors.append("boss")
    else:
      nextLocation = random.uniform(0, totalProbability)
      if nextLocation <= enemyProbability:
        floors.append("enemy")
      elif nextLocation <= enemyProbability + unknownProbability:
        floors.append("unknown")
      elif nextLocation <= enemyProbability + unknownProbability + shopProbability:
        floors.append("shop")
      elif nextLocation <= enemyProbability + unknownProbability + shopProbability + campfireProbability:
        floors.append("campfire")
      else:
        floors.append("elite")
  return floors

generatedMap = generateMap()

display(generatedMap)
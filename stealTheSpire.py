# "math" allows me to do logarithms for weighted random probability
import math
# "os" will be used to clear the screen before displaying the updated screen only
import os
# "random" is a vital library which will allow for randomness throughout the game
import random
# "sqlite3" will be used to handle the database
import sqlite3
# "json" allows me to import a dictionary as a string then process it to change its to back to a dictionary
import json

# Constant that contains the screen without a page displayed (229 x 70)
# Created using this method to save space because the lines are long and there are many of them
lineOneAsList = ["-" * 231]
nextLineString = "|" + " " * 229 + "|"
restOfLinesInList = [nextLineString for _ in range(70)]
BLANKSCREEN = lineOneAsList + restOfLinesInList

# Constants that contain a card without any information and the locations of all the components of a card (19 x 11)
BLANKCARD = [
  "/-------------------\\",
  "| |                 |",
  "|-------------------|",
  "|                   |",
  "|                   |",
  "|                   |",
  "|-------------------|",
  "|                   |",
  "|                   |",
  "|                   |",
  "|                   |",
  "|                   |",
  "\\-------------------/",
]

# All locations are called "TOPLEFT" and are of the format [*character index*, *line index*]
CARDENERGYCOSTTOPLEFT = [1, 1]
CARDNAMETOPLEFT = [4, 1]
CARDNAMETOPRIGHT = [18, 1]
CARDASCIIARTTOPLEFT = [2, 3]
CARDTYPETOPLEFT = [7, 6]
CARDDESCRIPTIONTOPLEFT = [1, 7]

# Constants that contain the locations of all components of the combat screen
COMBATPLAYERTOPLEFT = [3, 20]
COMBATENEMYTOPLEFT = [100, 5]
COMBATPOTIONTOPLEFT = [2, 1]
COMBATRELICTOPLEFT = [2, 4]

# Constants that contain the locations of all components of the map screen
MAPMAPTOPLEFT = [90, 20]
MAPKEYTOPLEFT = [75, 20]

# Screen separation string and its location
SCREENSEPARATIONSTRING = "-" * 229
SCREENSEPARATIONLOCATION = [1, 3]

# Constant that contains the default player ASCII art
DEFAULTPLAYERASCII = [
  "                                                     ▄▄▄▄███▄▄                  ",
  "                                                     ██████████▄                ",
  "                                                    █████████▀██▄               ",
  "                                                    ████████████▀               ",
  "                                                    ▐█████████▀                 ",
  "                                                ▄██████████████▄▄▄              ",
  "                                              ▄██████████████████████▄          ",
  "▐▄                                            ████████████████████████▄         ",
  "█████████▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▄█████████████████████████          ",
  "▀▀▀▀▀▀▀███████████▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▀████████████████████████           ",
  "                                               ███████████████████████          ",
  "                                                  ▄████████████▌ █████▌         ",
  "                                                 ▄█████████████▌  ▀██▀          ",
  "                                               ▄█████████████████               ",
  "                                              ▐██████████████████▄              ",
  "                                              █████████████████████             ",
  "                                            ▄███████████████████████▄           ",
  "                                          ▄███████████████████████████          ",
  "                                         ████████████▀▀▀▀▀█████████████         ",
  "                                        ███████████▀        ▀▀██████████        ",
  "                                       ███████████              ▀███████▄▄      ",
  "                                       █████████▀                 ▀███████▌     ",
  "                                        ██████▀                     ███████▄    ",
  "                                         ████                        ▀▀▀█████   ",
  "                                         ▐███                            ▀█████▄",
  "                                         ████                              ▀████",
  "                                      ████▀▀▀                              ▄████",
  "                                                                          ███▀▀ ",
]

# Width of different objects ASCII arts
ENEMYWIDTH = 25
POTIONWIDTH = 2
RELICWIDTH = 4

# Constants that describe the map for generation and processing
NUMBEROFFLOORS = 20
NUMBEROFLANES = 4

# Constants that contain the default enemy probabilities
DEFAULTENEMYPROBABILITY = 1
DEFAULTUNKNOWNPROBABILITY = 0.8
DEFAULTSHOPPROBABILITY = 0.1
DEFAULTRESTSITEPROBABILITY = 0.1
DEFAULTELITEPROBABILITY = 0.1

# Constants that contain the maximum number of certain types of locations for map generation
MAXSHOPS = 3
MAXRESTSITES = 4
MAXELITES = 3

# Constant with the location of the main menu on the page
MENUTOPLEFT = [4, 2]

class Player:
  # When the player class is initiated, a default player with all attributes is made and the settings are taken into account
  def __init__(self, settings) -> None:
    # Default attributes of all initialised player objects
    self.HP = 80
    self.maxHP = 80
    self.deck = [
      # 5 "Strike" cards
      Card(0), Card(0), Card(0), Card(0), Card(0),
      # 4 "Defend" cards
      Card(1), Card(1), Card(1), Card(1),
      # A "Base" card
      Card(2)
    ]
    self.displayableDeck = None

    # Combat attributes will be set at the start of each combat
    self.hand = None
    self.drawPile = None
    self.discardPile = None
    self.exhaustPile = None
    self.block = None
    self.vulnerability = None
    self.weakness = None
    self.strength = None

    # The setting of difficulty is taken into account when creating the initial luck attribute
    if settings["difficulty"] == 1:
      self.luck = 3
    elif settings["difficulty"] == 2:
      pass

    self.gold = 100

    # Initialise with default relic
    self.relics = [Relic(0)]
    self.potions = []
    self.floor = -1
    self.lane = -1
    self.baseEnergy = 3
    self.ASCIIArt = DEFAULTPLAYERASCII
  # All functions that return and set the attributes so that the are not accessed directly by the code at any point
  def returnHP(self) -> int:
    """Return the player's HP"""
    return self.HP

  def setHP(self, HP) -> None:
    """Update the player's HP to the inputted value"""
    self.HP = HP

  def returnMaxHP(self) -> int:
    """Return the player's maximum HP"""
    return self.maxHP

  def setMaxHP(self, maxHP) -> None:
    """Update the player's maximum HP to the inputted value"""
    self.maxHP = maxHP

  def returnLuck(self) -> int:
    """Return the player's luck"""
    return self.luck

  def setLuck(self, luck) -> None:
    """Update the player's luck to the inputted value"""
    self.luck = luck

  def returnFloorNumber(self) -> int:
    """Return the player's current floor number"""
    return self.floor

  def setFloor(self, floorNumber) -> None:
    """Update the player's current floor number to the inputted value"""
    self.floor = floorNumber

  def returnLaneIndex(self) -> int:
    """Return the player's current lane index"""
    return self.lane

  def setLane(self, lane) -> None:
    """Update the player's current lane index to the inputted value"""
    self.lane = lane

  def returnGold(self) -> int:
    """Return the player's gold"""
    return self.gold
  def setGold(self, gold) -> None:
    """Update the player's gold to the inputted value"""
    self.gold = gold

  def returnCardFromHand(self, cardIndex) -> object:
    """Return the  card for the player's hand with the inputted index"""
    cardToReturn = self.hand[cardIndex]
    return cardToReturn

  def returnCardEffects(self, card) -> str:
    """Function to return a list of all the effects on an inputted card"""
    effectList = []
    effectList.append(card.effect1)
    # If the card has more than one effect add the rest to the effect list
    if card.effect2:
      effectList.append(card.effect2)
    if card.effect3:
      effectList.append(card.effect3)

    return effectList

  def calculateDamageToDeal(self, amount) -> int:
    """Calculate how much damage the player deals in their current state"""
    # Add strength
    amount += self.strength
    # If the player is weak then deal 25% less damage
    if self.weakness > 0:
      amount *= 0.75
      amount = int(amount)

    return amount

class Card:
  def __init__(self, CardID) -> None:
    # Get the record of the card that has been inputted
    # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
    connection = sqlite3.connect("stealTheSpire.db")
    cursor = connection.cursor()
    cardRecord = cursor.execute("""
    SELECT
      Name,
      Description,
      Type,
      Price,
      EnergyCost,
      ASCIIArt,
      Effect1,
      Effect2,
      Effect3
    FROM
      cards
    WHERE
      CardID = %s
    """ % str(CardID)).fetchall()[0]

    connection.commit()
    connection.close()

    # Set the attributes that have been imported from the database
    self.name = cardRecord[0]
    description = cardRecord[1].split("|")
    self.description = description
    self.type = cardRecord[2]
    self.price = cardRecord[3]
    self.energyCost = cardRecord[4]
    ASCIIArt = cardRecord[5].split("|")
    self.ASCIIArt = ASCIIArt
    self.effect1 = cardRecord[6]
    self.effect2 = cardRecord[7]
    self.effect3 = cardRecord[8]

    # ASCII art of the card is generated once all of the attributes that make up the card are imported
    self.CardASCII = self.generateASCIICard()

    # The summary of the card is also generated once all of the attributes that make up the card are imported
    self.summary = self.summariseCard()

  def generateASCIICard(self) -> list[str]:
    """Generate the display of the card object once all the attributes are imported"""
    card = BLANKCARD

    # Overlay name onto card
    nameLength = len(self.name)
    nameCentredTopLeft = calculateCentredTopLeft(nameLength, CARDNAMETOPLEFT, CARDNAMETOPRIGHT)
    nameAsList = [self.name]
    card = overlay(card, nameAsList, nameCentredTopLeft)

    # Overlay ASCIIArt, description, type and energyCost onto card
    ASCIIArtLocation = CARDASCIIARTTOPLEFT
    card = overlay(card, self.ASCIIArt, ASCIIArtLocation)
    descriptionLocation = CARDDESCRIPTIONTOPLEFT
    card = overlay(card, self.description, descriptionLocation)
    typeAsList = [self.type]
    cardTypeLocation = CARDTYPETOPLEFT
    card = overlay(card, typeAsList, cardTypeLocation)
    energyCostAsList = [str(self.energyCost)]
    energyLocation = CARDENERGYCOSTTOPLEFT
    card = overlay(card, energyCostAsList, energyLocation)

    return card

  def summariseCard(self) -> str:
    """Using the card objects imported attributes create the summary of the card"""
    descriptionAsString = " ".join(self.description)
    summary = "The " + self.type + " card '" + self.name + "' costs " + str(self.energyCost) + " energy to play and has the effect '" + descriptionAsString + "'."
    return summary

class Enemy:
  def __init__(self, EnemyID) -> None:
    # Get the record of the enemy that has been inputted
    # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
    connection = sqlite3.connect("stealTheSpire.db")
    cursor = connection.cursor()

    enemyRecord = cursor.execute("""
    SELECT
      Name,
      BaseHP,
      ASCIIArt,
      MoveSet,
      Move1,
      Move2,
      Move3,
      Move4,
      Move5
    FROM
      enemies
    WHERE
      EnemyID = %s
    """ % str(EnemyID)).fetchall()[0]

    connection.commit()
    connection.close()

    # Set the attributes that have been imported from the database
    self.name = enemyRecord[0]
    self.HP = enemyRecord[1]
    ASCIIArt = enemyRecord[2].split("|")
    self.ASCIIArt = ASCIIArt
    self.moveSet = enemyRecord[3]
    self.move1 = enemyRecord[4]
    self.move2 = enemyRecord[5]
    self.move3 = enemyRecord[6]
    self.move4 = enemyRecord[7]
    self.move5 = enemyRecord[8]

    # Process the moveset of the enemy and then add it a dictionary that uses the turn as the key and the move as the value
    moves = self.processMoveSet(self.moveSet)
    # This will be a dictionary of what the moves will be on each turn.
    self.currentIntention = {}
    moveNumber = 1
    for move in moves:
      currentTurnName = "turn" + str(moveNumber)
      self.currentIntention[currentTurnName] = move
      moveNumber += 1

    # Default variables for combat that will be reset each combat sequence
    self.block = 0
    self.vulnerability = 0
  def processMoveSet(self, string) -> list[str]:
    """Process the moves of a move set using recursion"""
    # Remove any spaces by iterating through all characters in the term and ignoring them if they are a space
    stringWithoutSpaces = ""
    for character in string:
      if character != " ":
        stringWithoutSpaces += character
    string = stringWithoutSpaces

    # All terms initially end in a "*" character so remove the "*", if it is present
    lastCharacter = len(string) - 1
    if string[lastCharacter] == "*":
      string = string[:lastCharacter]

    # Test if the term in all in one brackets by counting how many times all brackets are closed
    numberOfTimesNoBracketsBegins = 0
    openBrackets = 0
    if string[0] == "(":
      for character in string:
        if character == "(":
          openBrackets += 1
        elif character == ")":
          openBrackets -= 1
          if openBrackets == 0:
            numberOfTimesNoBracketsBegins += 1

      # If the term only has all brackets closed once then it is all in once bracket so remove the bracket
      if numberOfTimesNoBracketsBegins == 1:
        # Removes the first "("
        string = string[1:]
        # The number of characters after the close bracket can vary (e.g. from ":30" having three and ":100" having four) so remove all characters after and including the last ")" using a while loop
        lastCloseBracketRemoved = False
        while lastCloseBracketRemoved == False:
          lastCharacter = len(string) - 1
          if string[lastCharacter] == ")":
            lastCloseBracketRemoved = True
          string = string[:lastCharacter]
    # If, after cleaning the term, all that is left is a single move, return that move
    numberOfColons = len(string.split(":")) - 1
    if numberOfColons == 1:
      moveAndProbability = string.split(":")
      move = moveAndProbability[0]
      moveList = [move]
      return moveList

    # List to be filled with the moves to be returned
    moveList = []

    # To test if the term consists of multiple terms separated by commas then:
    # 1 Split the term but outer commas
    # 2 Test if the number of terms produced by this is greater than 1

    # If the number of terms is greater than 1
    # 3 Call this function with those terms
    # 4 Iterate through the returned move lists, adding all moves to the move list of this function

    # 1
    # To make sure only outer commas split the term whether the current character is in a bracket is checked
    openBrackets = 0
    terms = {}
    currentTermIndex = 0
    for character in string:
      currentTermName = "term" + str(currentTermIndex)
      if character == "(":
        openBrackets += 1
        # If the current term has not been made in the terms dictionary then make it with the new term
        try:
          terms[currentTermName] += character
        except:
          terms[currentTermName] = character
      elif character == ")":
        openBrackets -= 1
        terms[currentTermName] += character
      elif character == "," and openBrackets == 0:
        currentTermIndex += 1
      else: # Any character that is not "(", ")" or "," reach this point
        # If the current term has not been made in the terms dictionary then make it with the new term
        try:
          terms[currentTermName] += character
        except:
          terms[currentTermName] = character

    # 2
    if len(terms) > 1:
      for termName in terms:
        currentTerm = terms[termName]
        # 3
        returnedMoves = self.processMoveSet(currentTerm)
        # 4
        for move in returnedMoves:
          moveList.append(move)
      return moveList

    # At this point if the function still has not returned anything then there must be an outer "|" that is not in brackets with no outer commas
    # If the current term is "m1:50 | (m2:50 | m3:50):50" only split with respect to outer "|"s

    # To achieve this:
    # 1 Do the, previously used and explained, openBrackets = 0, terms = {}, currentTerm = 0 method to split by the outer layer of "|"s
    # 2 Do the, previously used and explained, openBrackets = 0, terms = {}, currentTerm = 0 method to split the outer layer of ":"s, leaving terms and their probabilities
    # 3 Calculate the next term based on probabilities
    # 4 Call this function on that term
    # 5 Iterate through the returned move list, adding all moves to the move list of this function

    # 1
    openBrackets = 0
    terms = {}
    currentTermIndex = 0
    for character in string:
      currentTermName = "term" + str(currentTermIndex)
      if character == "(":
        openBrackets += 1
        try:
          terms[currentTermName] += character
        except:
          terms[currentTermName] = character
      elif character == ")":
        openBrackets -= 1
        terms[currentTermName] += character
      elif character == "|" and openBrackets == 0: # Notice "|" rather than the previous ","
        currentTermIndex += 1
      else:
        try:
          terms[currentTermName] += character
        except:
          terms[currentTermName] = character

    # 2
    termsAndProbabilities = {}
    totalProbability = 0
    for termName in terms:
      currentTerm = terms[termName]
      openBrackets = 0
      probability = ""
      currentTermIndex = 0
      for character in currentTerm:
        if currentTermIndex == 1:
          probability += character
        elif character == "(":
          openBrackets += 1
        elif character == ")":
          openBrackets -= 1
        elif character == ":" and openBrackets == 0:
          currentTermIndex += 1

      # Terms are added with their probability to the terms and probability dictionary
      probability = int(probability)
      termsAndProbabilities[currentTerm] = probability
      # As the terms are split by "|"s the total probability accumulates so that the random term can be generated
      totalProbability += probability

    # 3
    # A random number within the bounds of all of the probabilities is produced
    # If it is between the previous cumulative probability and the that plus the probability of the term being tested then that term gets added to this functions move list and returned
    generatedTermProbability = random.uniform(0, totalProbability)
    cummulativeProbability = 0
    for term in termsAndProbabilities:
      termProbability = termsAndProbabilities[term]
      cummulativeProbability += termProbability
      if generatedTermProbability <= cummulativeProbability:
        # 4
        returnedMoves = self.processMoveSet(term)
        moveList = []
        # 5
        for move in returnedMoves:
          moveList.append(move)
        return moveList

    # If this point is met then there must be an error in the move set
    print("This input has been erroneos", string)

  def generateMoreMoves(self, string) -> list[str]:
    """Process the last term of the move set. Used if the turn is out of range of the initially returned moves"""
    # The last move will always be after the last outer ","
    # Therefore split the move set by outer ","s and process the last term
    # Explained in processMoveSet function
    openBrackets = 0
    terms = {}
    currentTermIndex = 0
    for character in string:
      currentTermName = "term" + str(currentTermIndex)
      if character == "(":
        openBrackets += 1
        try:
          terms[currentTermName] += character
        except:
          terms[currentTermName] = character
      elif character == ")":
        openBrackets -= 1
        terms[currentTermName] += character
      elif character == "," and openBrackets == 0:
        currentTermIndex += 1
      else:
        try:
          terms[currentTermName] += character
        except:
          terms[currentTermName] = character

    termKeyList = list(terms.keys())
    lastTermKey = termKeyList[-1]
    newMoves = self.processMoveSet(terms[lastTermKey])

    return newMoves
  def getMove(self, turnNumber) -> str:
    """Get what the enemy will do on a certain turn"""
    currentTurn = "turn" + str(turnNumber)
    # If the turn does not have a move already generated then generate it
    # This may generate multiple moves so if it does add all of them to dictionary of intentions for the next few turns
    try:
      move = self.currentIntention[currentTurn]
    except:
      newMoves = self.generateMoreMoves(self.moveSet)
      for moveIndex, move in enumerate(newMoves):
        currentTurn = "turn" + str(turnNumber + moveIndex)
        self.currentIntention[currentTurn] = move
      move = self.currentIntention[currentTurn]
    # Either through the turn already existing or generation of the turn the move variable will contain this turns move
    return move

  def takeDamage(self, amount) -> None:
    """Decrease the enemy's HP by the amount inputted"""
    # If the enemy is vulnerable then increase the amount value by 50% more damage
    if self.vulnerability > 0:
      amount *= 1.5
      # Round down as HP is always in integers
      amount = int(amount)
    # If less than 0 HP left then set HP to 0
    if (self.HP - amount) < 0:
      self.HP = 0
    else:
      self.HP -= amount

class Monster(Enemy):
  def __init__(self, EnemyID) -> None:
    Enemy.__init__(self, EnemyID)

    self.type = "Monster"

    # Get the record of the monster that has been inputted
    # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
    connection = sqlite3.connect("stealTheSpire.db")
    cursor = connection.cursor()

    enemyTypeRecord = cursor.execute("""
    SELECT
      enemy_types.HPRandomness,
      enemy_types.BaseGold,
      enemy_types.GoldRandomness,
      enemy_types.Size
    FROM
      enemies,
      enemy_types
    WHERE
      EnemyID = %s
      AND enemies.EnemyTypeID = enemy_types.EnemyTypeID
    """ % str(EnemyID)).fetchall()[0]

    connection.commit()
    connection.close()

    # Set the attributes that have been imported from the database
    self.HPRandomness = enemyTypeRecord[0]
    self.HP += random.randint(0, self.HPRandomness)
    self.initialHP = self.HP
    baseGold = enemyTypeRecord[1]
    self.goldRandomness = enemyTypeRecord[2]
    self.goldDrop = baseGold + random.randint(0, self.goldRandomness)
    self.size = enemyTypeRecord[3]

class Elite(Enemy):
  def __init__(self, EnemyID) -> None:
    Enemy.__init__(self, EnemyID)

    self.type = "Elite"

    # Get the record of the elite that has been inputted
    # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
    connection = sqlite3.connect("stealTheSpire.db")
    cursor = connection.cursor()

    enemyTypeRecord = cursor.execute("""
    SELECT
      enemy_types.HPRandomness,
      enemy_types.BaseGold,
      enemy_types.GoldRandomness,
      enemy_types.Size,
      enemies.ConditionType,
      enemies.MoveSetAfterCondition
    FROM
      enemies,
      enemy_types
    WHERE
      EnemyID = %s
      AND enemies.EnemyTypeID = enemy_types.EnemyTypeID
    """ % str(EnemyID)).fetchall()[0]

    connection.commit()
    connection.close()

    # Set the attributes that have been imported from the database
    HPRandomness = enemyTypeRecord[0]
    self.HP += random.randint(0, HPRandomness)
    self.initialHP = self.HP
    baseGold = enemyTypeRecord[1]
    goldRandomness = enemyTypeRecord[2]
    self.goldDrop = baseGold + random.randint(0, goldRandomness)
    self.size = enemyTypeRecord[3]

    # Attributes specific to the elite subclass
    self.conditionType = enemyTypeRecord[4]
    self.moveSetAfterCondition = enemyTypeRecord[5]

class Boss(Enemy):
  def __init__(self, EnemyID) -> None:
    Enemy.__init__(self, EnemyID)

    self.type = "Boss"

    # Get the record of the boss that has been inputted
    # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
    connection = sqlite3.connect("stealTheSpire.db")
    cursor = connection.cursor()

    enemyTypeRecord = cursor.execute("""
    SELECT
      enemy_types.HPRandomness,
      enemy_types.BaseGold,
      enemy_types.GoldRandomness,
      enemy_types.Size,
      enemies.ConditionType,
      enemies.MoveSetAfterCondition
    FROM
      enemies,
      enemy_types
    WHERE
      EnemyID = %s
      AND enemies.EnemyTypeID = enemy_types.EnemyTypeID
    """ % str(EnemyID)).fetchall()[0]

    connection.commit()
    connection.close()

    # Set the attributes that have been imported from the database
    HPRandomness = enemyTypeRecord[0]
    self.HP += random.randint(0, HPRandomness)
    self.initialHP = self.HP
    baseGold = enemyTypeRecord[1]
    goldRandomness = enemyTypeRecord[2]
    self.goldDrop = baseGold + random.randint(0, goldRandomness)
    self.size = enemyTypeRecord[3]
    # Attributes specific to the elite subclass
    self.conditionType = enemyTypeRecord[4]
    self.moveSetAfterCondition = enemyTypeRecord[5]

class Relic:
  def __init__(self, RelicID) -> None:
    # Get the record of the relic that has been inputted
    # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
    connection = sqlite3.connect("stealTheSpire.db")
    cursor = connection.cursor()

    relicRecord = cursor.execute("""
    SELECT
      Name,
      Description,
      Rarity,
      Price,
      PriceRandomness,
      ASCIIArt,
      Effect1,
      Effect2,
      Effect3
    FROM
      relics
    WHERE
      RelicID = %s
    """ % str(RelicID)).fetchall()[0]

    connection.commit()
    connection.close()

    # Set the attributes that have been imported from the database
    self.name = relicRecord[0]
    self.description = relicRecord[1]
    self.rarity = relicRecord[2]
    self.price = relicRecord[3]
    priceRandomness = relicRecord[4]
    self.price += random.randint(0, priceRandomness)
    ASCIIArt = relicRecord[5].split("|")
    self.ASCIIArt = ASCIIArt
    self.effect1 = relicRecord[6]
    self.effect2 = relicRecord[7]
    self.effect3 = relicRecord[8]

class Potion:
  def __init__(self, PotionID) -> None:
    # Get the record of the potion that has been inputted
    # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
    connection = sqlite3.connect("stealTheSpire.db")
    cursor = connection.cursor()

    potionRecord = cursor.execute("""
    SELECT
      Name,
      Description,
      Rarity,
      Price,
      PriceRandomness,
      ASCIIArt,
      Effect1,
      Effect2
    FROM
      potions
    WHERE
      PotionID = %s
    """ % str(PotionID)).fetchall()[0]

    connection.commit()
    connection.close()

    # Set the attributes that have been imported from the database
    self.name = potionRecord[0]
    self.description = potionRecord[1]
    self.rarity = potionRecord[2]
    self.price = potionRecord[3]
    priceRandomness = potionRecord[4]
    self.price += random.randint(0, priceRandomness)
    ASCIIArt = potionRecord[5].split("|")
    self.ASCIIArt = ASCIIArt
    self.effect1 = potionRecord[6]
    self.effect2 = potionRecord[7]
# The next few functions are to control the combat sequence

def combat(player, enemies) -> object:
  """Processes combat given the player and enemies. Returns the new player object after combat"""
  combatOver = False
  playersTurn = True
  turnNumber = 0

  messageToDisplay = []
  while combatOver == False:
    if playersTurn == True:
      # The turn increments each new instance of the player's turn starting (first turn is one)
      turnNumber += 1
      while playersTurn == True:
        # Enemy intention must be decided so that it can be displayed
        for enemyIndex, enemy in enumerate(enemies):
          enemy.getMove(turnNumber)
          # Store the local "enemy" variable into the functions enemy list to update it with the new intention if one had to be calculated
          enemies[enemyIndex] = enemy

        # Display the screen each time the player's turn is iterated through
        screen = calculateCombatScreen(player, enemies, turnNumber)
        displayScreen(screen, messageToDisplay)
        # Clear the message to display once it has been displayed
        messageToDisplay.clear()

        inputtedDecision = input("Input decision:\n")
        # To help the user, tell them what their last input was
        if inputtedDecision:
          messageToDisplay.append("Your previous input was: '%s'." % inputtedDecision)
        else:
          # If there were no input then state that
          messageToDisplay.append("You did not input anything.")
        # Convert to lowercase so input does not have to be precise
        inputtedDecision = inputtedDecision.lower()

        # Check if input is valid
        validInput = checkCombatInput(inputtedDecision, player, enemies)
        # If the input is not valid then add a message stating this to the player for the next time the screen is refreshed
        if not validInput:
          messageToDisplay.append("Input is not valid")
        else: # Input is valid
          # End the move of the player ending while loop, when requested
          if inputtedDecision == "end turn":
            playersTurn = False

          # Execute the other types of inputs
          inputItem = inputtedDecision.split(" ")
          keyWord = inputItem[0]
          if keyWord == "card":
            playCard(input)
          elif keyWord == "potion":
            usePotion(input)

    else: # Not the players turn so process enemy moves and make it the players turn
      playersTurn = True

def calculateCombatScreen(player, enemies, turnNumber) -> list:
  """Given the player object, the enemy objects in a list and the turn number create the combat screen to be displayed"""
  screen = BLANKSCREEN

  # Overlay the screen with a separator for the top of the screen to be separate
  screenSeparationString = SCREENSEPARATIONSTRING
  screenSeparationLocation = SCREENSEPARATIONLOCATION
  screen = overlay(screen, [screenSeparationString], screenSeparationLocation)

  # Place the player on the screen
  playerLocation = COMBATPLAYERTOPLEFT
  screen = overlay(screen, player.ASCIIArt, playerLocation)

  potions = player.potions
  # Overlay all of the potions with their intentions overhead
  currentPotionTopLeft = COMBATPOTIONTOPLEFT
  for potion in potions:
    potionASCII = potion.ASCIIArt
    potionLocation = currentPotionTopLeft
    screen = overlay(screen, potionASCII, potionLocation)
    potionWidth = POTIONWIDTH
    currentPotionTopLeft[0] += potionWidth + 1

  relics = player.relics
  # Overlay all of the relics with their intentions overhead
  currentRelicTopLeft = COMBATRELICTOPLEFT
  for relic in relics:
    relicASCII = relic.ASCIIArt
    relicLocation = currentRelicTopLeft
    screen = overlay(screen, relicASCII, relicLocation)
    relicWidth = RELICWIDTH
    currentRelicTopLeft[0] += relicWidth + 1

  # Overlay all of the enemies with their intentions overhead
  currentEnemyTopLeft = COMBATENEMYTOPLEFT
  for enemy in enemies:
    # Each enemy has their 1. intention, 2. ASCII art and 3. health overlaid
    # 1. intention
    intentionToOverlay = [enemy.getMove(turnNumber)]
    intentionLocation = currentEnemyTopLeft
    intentionLocation[0] += (ENEMYWIDTH // 2) - 1
    screen = overlay(screen, intentionToOverlay, intentionLocation)
    # 2. ASCII art
    enemyASCII = enemy.ASCIIArt
    enemyLocation = currentEnemyTopLeft
    enemyLocation[1] += 3
    screen = overlay(screen, enemyASCII, enemyLocation)
    # 3. health
    HP = enemy.HP
    initialHP = enemy.initialHP
    HPInfoLocation = currentEnemyTopLeft
    HPInfoLocation[0] += (ENEMYWIDTH // 2) - 3
    HPInfoLocation[1] += 14
    HPInfo = [str(HP) + "/" + str(initialHP)]
    screen = overlay(screen, HPInfo, HPInfoLocation)

    # After the overlaying the top left is shifted for the next enemy to be displayed
    currentEnemyTopLeft[0] += ENEMYWIDTH + 2

  return screen

# These functions are incomplete but exist to allow other functions to work and make sense

def playCard(input) -> None:
  """Play the card that is at the inputted index in the player's hand"""
  pass

def usePotion(input) -> None:
  """Use the potion that is at the inputted index in the player's selection of potions"""
  pass

def checkCombatInput(userInput, player, enemies) -> bool:
  """Return whether the input is valid based on the type of input and the other aspects of it"""
  return True
# The next bunch of functions are for the generation, display and traversal of the map

def generateBasicMap() -> list[list]:
  """Return a list of the default number of lanes with a default number of floors"""
  # Set up for the iteration that will create each lane with each of its loops
  numOfFloors = NUMBEROFFLOORS
  numberOfLanes = NUMBEROFLANES
  map = []

  # Creation of what floor the chests will be on
  minimumChestLocation = int(numOfFloors * 0.4)
  maximumChestLocation = int(numOfFloors * 0.6)
  chestFloor = random.randint(minimumChestLocation, maximumChestLocation)
  for _ in range(numberOfLanes):
    # Initiating the probabilities for a new lane
    enemyProbability = DEFAULTENEMYPROBABILITY
    unknownProbability = DEFAULTUNKNOWNPROBABILITY
    # At first it is unlikely have shops, rest sites and elite, hence the multiplier that makes them less likely
    shopProbability = DEFAULTSHOPPROBABILITY * 0.1
    restsiteProbability = DEFAULTRESTSITEPROBABILITY * 0.1
    eliteProbability = DEFAULTELITEPROBABILITY * 0.1

    # Set up for storing the floors and the number of each type of floor
    lane = []
    numberOfEachLocation = {
      "enemy": 0,
      "unknown": 0,
      "shop": 0,
      "restsite": 0,
      "elite": 0,
    }
    for floorNumber in range(numOfFloors):
      # Tests for special floors. If so then add them to the lanes floor list
      if floorNumber == 0:
        lane.append("enemy")
      elif floorNumber == chestFloor:
        lane.append("chest")
      elif floorNumber == numOfFloors - 2:
        lane.append("restsite")
      elif floorNumber == numOfFloors - 1:
        lane.append("boss")
      else: # Not a special floor
        # Generate a random next location by using the sum of the probabilities as an upper bound for a random number and whatever location that is within the cumulative probability of is generated
        totalProbability = enemyProbability + unknownProbability + shopProbability + restsiteProbability + eliteProbability
        nextLocation = random.uniform(0, totalProbability)
        if nextLocation <= enemyProbability:
          locationType = "enemy"
        elif nextLocation <= enemyProbability + unknownProbability:
          locationType = "unknown"
        elif nextLocation <= enemyProbability + unknownProbability + shopProbability:
          locationType = "shop"
        elif nextLocation <= enemyProbability + unknownProbability + shopProbability + restsiteProbability:
          locationType = "restsite"
        elif nextLocation <= enemyProbability + unknownProbability + shopProbability + restsiteProbability + eliteProbability:
          locationType = "elite"
        # Add the generated floor to the current lanes floor list
        lane.append(locationType)
        # Update the probabilities based on their previous states and the location just generated
        numberOfEachLocation[locationType] += 1
        (
          enemyProbability,
          unknownProbability,
          shopProbability,
          restsiteProbability,
          eliteProbability
        ) = updateProbabilities(
          enemyProbability,
          unknownProbability,
          shopProbability,
          restsiteProbability,
          eliteProbability,
          numberOfEachLocation,
          locationType
        ) # Formatted like this to not have to wrap around page

    # Add the lane to the list of all lanes
    map.append(lane)
  return map

def updateProbabilities(enemyProb, unknownProb, shopProb, restsiteProb, eliteProb, numberOfEachLocation, locationType) -> str:
  """Depending on the location that is generated change all of the probabilities of locations"""
  # All instances of the word "probability" are shortened to "prob" so the text doesn't wrap

  # For all types of locations decrease their probability if they are the location type
  # Otherwise make them tend to their default value

  if locationType == "enemy":
    enemyProb *= 0.75
  elif enemyProb != 0:
    # Make the probability closer to the default
    defaultProb = DEFAULTENEMYPROBABILITY
    defaultApproachingMultiplier = calculateDefaultApproachingMultiplier(enemyProb, defaultProb)
    enemyProb *= defaultApproachingMultiplier
  if locationType == "unknown":
    unknownProb *= 0.75
  elif unknownProb != 0:
    # Make the probability closer to the default
    defaultProb = DEFAULTUNKNOWNPROBABILITY
    defaultApproachingMultiplier = calculateDefaultApproachingMultiplier(unknownProb, defaultProb)
    unknownProb *= defaultApproachingMultiplier
  if locationType == "shop":
    # If the maximum number of this location is met then reduce the probability to 0
    maximumNumberOfShops = MAXSHOPS
    if numberOfEachLocation[locationType] == maximumNumberOfShops:
      shopProb = 0
    else:
      shopProb *= 0.1
  elif shopProb != 0:
    # Make the probability closer to the default if it has not been set to 0
    defaultProb = DEFAULTSHOPPROBABILITY
    defaultApproachingMultiplier = calculateDefaultApproachingMultiplier(shopProb, DEFAULTSHOPPROBABILITY)
    shopProb *= defaultApproachingMultiplier
  if locationType == "restsite":
    # If the maximum number of this location is met then reduce the probability to 0
    maximumNumberOfRestsites = MAXRESTSITES
    if numberOfEachLocation[locationType] == maximumNumberOfRestsites:
      restsiteProb = 0
    else:
      restsiteProb *= 0.1
    # Rest sites greatly increase the probability of elites
    eliteProb *= 2
  elif restsiteProb != 0:
    # Make the probability closer to the default if it has not been set to 0
    defaultProb = DEFAULTRESTSITEPROBABILITY
    defaultApproachingMultiplier = calculateDefaultApproachingMultiplier(restsiteProb, defaultProb)
    restsiteProb *= defaultApproachingMultiplier
  if locationType == "elite":
    # If the maximum number of this location is met then reduce the probability to 0
    maximumNumberOfElites = MAXELITES
    if numberOfEachLocation[locationType] == maximumNumberOfElites:
      eliteProb = 0
    else:
      eliteProb *= 0.1
  elif eliteProb != 0:
    # Make the probability closer to the default if it has not been set to 0
    defaultProb = DEFAULTELITEPROBABILITY
    defaultApproachingMultiplier = calculateDefaultApproachingMultiplier(eliteProb, defaultProb)
    eliteProb *= defaultApproachingMultiplier

  return enemyProb, unknownProb, shopProb, restsiteProb, eliteProb

def calculateDefaultApproachingMultiplier(probability, defaultProbability) -> float:
  """Given the current probability and the default probability return the multiplier to return the current probability to it's default"""
  # How this calculation works is illustrated in the documented design section
  midPoint = (probability * 1.8 + defaultProbability * 0.2) / 2
  multiplier = midPoint / probability
  return multiplier

def createComplexMap(simpleMap) -> dict:
  """Given a list of lanes create a random graph that connects adjacent floors, sometimes connects lanes with diagonal edges and does not allow for the overlapping in diagonal edges"""
  # This function consists of 3 parts
  #   1. Create a graph with all possible edges between location vertices
  #   2. Remove a lot of those edges leaving all edges that connect adjacent floors and some randomly chosen diagonal edges
  #   3. Make sure that no edges intersect. If they do then remove the diagonal that goes downwards

  # Set up for the edge list and the dictionary for what location is at each vertex
  complexMapEdgeList = {}
  vertexLocationType = {}

  # Declaring variables to be used in important calculations
  numberOfLanes = NUMBEROFLANES
  numberOfFloors = NUMBEROFFLOORS

  # 1.
  for currrentLaneIndex, lane in enumerate(simpleMap):
    currentLaneLetter = chr(ord('a') + currrentLaneIndex)
    # Floor indexing begins at 0
    for floor, location in enumerate(lane):
      currentLocationVertexIndex = currentLaneLetter + str(floor)
      nextFloorNumber = floor + 1
      possibleNextLocations = []
      # This loop tries the three locations in front of the current location
      for laneAddition in range(-1, 2):
        nextLaneIndex = currrentLaneIndex + laneAddition
        # Test to make sure that the next location is possible because it is in range AND it is not the last floor
        if nextLaneIndex >= 0 and nextLaneIndex <= (numberOfLanes - 1) and nextFloorNumber <= (numberOfFloors - 1):
          # Add this unique location index to the possible next locations using the next floor number
          nextLaneLetter = chr(ord('a') + nextLaneIndex)
          nextLocationVertexIndex = nextLaneLetter + str(nextFloorNumber)
          possibleNextLocations.append(nextLocationVertexIndex)

      # Store the current vertex with the list of possible next vertices
      complexMapEdgeList[currentLocationVertexIndex] = possibleNextLocations
      # Store the type of location in the appropriate dictionary
      vertexLocationType[currentLocationVertexIndex] = location

  # 2.
  for vertex in complexMapEdgeList:
    possibleNextLocations = complexMapEdgeList[vertex]
    # Test to make sure the current vertex isn't the boss battle which would cause errors
    if possibleNextLocations:
      currentLaneLetter = vertex[0]
      currentFloorNumber = int(vertex[1:])
      numberOfPossibleNextLocations = len(possibleNextLocations)

      # How this calculation works is illustrated in the documented design section
      generatedNumber = random.randint(1, 75)
      loggedNumber = math.log10(generatedNumber)
      roundedLog = int(loggedNumber)
      numberOfPossibilitiesToRemove = numberOfPossibleNextLocations + roundedLog - 2

      numberOfPossibilitiesLeft = numberOfPossibleNextLocations - numberOfPossibilitiesToRemove
      # If more than one possibility is left then
      if numberOfPossibilitiesLeft > 1:
        if numberOfPossibilitiesLeft != numberOfPossibleNextLocations:
          # Either the left or right diverging edge needs to be removed, decided by either edge of index 0 or 2 being popped
          optionsToRemove = [0,2]
          indexOfEdgeToRemove = random.choices(optionsToRemove)[0]
          complexMapEdgeList[vertex].pop(indexOfEdgeToRemove)
      else: # Only one possibility is left so remove all possible edges but the one that goes straight
        nextFloor = currentFloorNumber + 1
        vertexStraightAhead = currentLaneLetter + str(nextFloor)
        complexMapEdgeList[vertex] = [vertexStraightAhead]

  # 3.
  for vertex in complexMapEdgeList:
    possibleNextLocations = complexMapEdgeList[vertex]
    # If this vertex has multiple edges
    if len(possibleNextLocations) > 1:
      currentLaneLetter = vertex[0]
      currentFloorNumber = int(vertex[1:])
      # Variable for vertex that is straight ahead of the vertex being tested
      straightAheadVectorName = currentLaneLetter + str(currentFloorNumber + 1)
      # Loop to see if the diagonal edge intersects another
      for nextVertex in possibleNextLocations:
        nextLaneLetter = nextVertex[0]
        # To to vertex that is not straight ahead
        if currentLaneLetter != nextLaneLetter:
          # The vertex that needs to be tested to make sure its edge doesn't intersect will be on the same level as the vertex being tested
          adjacentVertexFloor = currentFloorNumber
          adjacentVectorName = nextLaneLetter + str(adjacentVertexFloor)
          adjacentVectorPossibleNextLocations = complexMapEdgeList[adjacentVectorName]
          # If this adjacent vertex has an edge that leads to the vertex straight ahead of the vertex being tested, set the edges to only go straight ahead on the top vertex
          if straightAheadVectorName in adjacentVectorPossibleNextLocations:
            complexMapEdgeList[vertex] = [straightAheadVectorName]

  return complexMapEdgeList, vertexLocationType

def returnMapAsContent(complexMapEdgeList, vertexLocationType) -> list:
  """Convert a complex map's edge list into an overlayable list of the map"""
  # Declare dictionary that will be filled with the lines of the map
  mapLinesAsDictionary = {}

  for vertex in complexMapEdgeList:
    # Declare the variables that will be used in important calculations by splitting the vertex between letters and numbers
    currentLaneLetter = vertex[0]
    currentFloorNumber = int(vertex[1:])

    locationType = vertexLocationType[vertex]
    # By default at vertices can go straight making the "-" default
    if locationType == "enemy":
      toAdd = "e-"
    elif locationType == "chest":
      toAdd = "c-"
    elif locationType == "unknown":
      toAdd = "u-"
    elif locationType == "shop":
      toAdd = "s-"
    elif locationType == "restsite":
      toAdd = "r-"
    elif locationType == "elite":
      toAdd = "E-"
    elif locationType == "boss":
      toAdd = "b" # Bosses end the map so do not connect forward
    # If the lane exists, add the current location, otherwise, create the lane with this location only
    try:
      mapLinesAsDictionary[currentLaneLetter] += toAdd
    except:
      mapLinesAsDictionary[currentLaneLetter] = toAdd

    # Create the crossing line below the current lane if it doesn't exist
    nextCrossingName = currentLaneLetter + "Crossing"
    try:
      mapLinesAsDictionary[nextCrossingName]
    except:
      mapLinesAsDictionary[nextCrossingName] = ""

    nextLocations = complexMapEdgeList[vertex]
    numberOfNextLocations = len(nextLocations)
    # If there is more than one edge to a vertex then add the necessary crossing line
    if numberOfNextLocations > 1:
      # Boolean variable that is later used to decide which crossing line to use and which character to place on the crossing line
      crossingBelow = False

      # This calculations decides if the crossing is below or above by getting the lane of the first edge in the edge list
      firstNextLocation = nextLocations[0]
      firstNextLocationLaneLetter = firstNextLocation[0]
      # If the first edge's lane is the same as the current lane then the crossing must be below as the edges are ordered top to bottom
      if firstNextLocationLaneLetter == currentLaneLetter:
        crossingBelow = True

      # Declaring locally in the function for use after selection
      crossingLane = ""
      crossingLaneToEdit = ""
      # If the crossing edge is down then import the crossing below the current lane, else above
      if crossingBelow:
        crossingLaneToEdit = currentLaneLetter + "Crossing"
        crossingLane = mapLinesAsDictionary[crossingLaneToEdit]
      else:
        previousLaneLetter = chr(ord(currentLaneLetter) - 1)
        crossingLaneToEdit = previousLaneLetter + "Crossing"
        crossingLane = mapLinesAsDictionary[crossingLaneToEdit]

      # If the crossing is below the current lane then the crossing line will need to be added to
      if crossingBelow:
        lengthOfCrossing = len(crossingLane)
        numberOfExistingCrossingFloors = lengthOfCrossing // 2
        floorsToAddBeforeCrossing = currentFloorNumber - numberOfExistingCrossingFloors
        crossingLane += "  " * floorsToAddBeforeCrossing
        # Once the correct spacing is made add the crossing
        crossingLane += " \\"

      else: # If the crossing is above then the space character that is in between the two floors needs to be replaced by a "/"
        indexOfSpaceToReplace = currentFloorNumber * 2 + 1
        crossingLane = crossingLane[:indexOfSpaceToReplace] + "/" + crossingLane[indexOfSpaceToReplace + 1:]

      # Place the new crossing line back into the dictionary
      mapLinesAsDictionary[crossingLaneToEdit] = crossingLane

    if numberOfNextLocations == 0:
      # This is the last location on the current lane
      # Make the rest of crossing line below this lane full of spaces so that it can have "/"s inserted into it from the next line
      crossingLaneToExtend = currentLaneLetter + "Crossing"
      crossingLane = mapLinesAsDictionary[crossingLaneToExtend]

      lengthOfCrossing = len(crossingLane)
      numberOfExistingCrossingFloors = lengthOfCrossing // 2

      floorsToAddBeforeCrossing = currentFloorNumber - numberOfExistingCrossingFloors

      crossingLane += "  " * floorsToAddBeforeCrossing

      # Place the new crossing line back into the dictionary
      mapLinesAsDictionary[crossingLaneToExtend] = crossingLane

  # Finally, convert the dictionary into a list so that it is the correct format for overlaying onto the screen
  mapAsContent = []
  for lineName in mapLinesAsDictionary:
    line = mapLinesAsDictionary[lineName]
    mapAsContent.append(line)

  return mapAsContent

def calculateMapScreen(mapAsContent) -> list:
  """Return a screen that contains the inputted map and key to understand the map"""
  screen = BLANKSCREEN

  # Overlay the map onto the screen
  mapLocation = MAPMAPTOPLEFT
  screen = overlay(screen, mapAsContent, mapLocation)

  # Create and overlay the key onto the map screen
  key = [
    "e = enemy",
    "u = unknown",
    "E = elite",
    "r = rest site",
    "c = chest",
    "s = shop",
    "b = boss"
  ]
  keyLocation = MAPKEYTOPLEFT
  screen = overlay(screen, key, keyLocation)

  return screen

def traverseMap(player, complexMap, nextLaneIndex) -> object:
  """Test if the player can move to the suggested lane. If so, move them there. If not tell the user why not"""
  error = None

  # Check if lane is within range of existing lanes
  if nextLaneIndex >= 0 and nextLaneIndex <= NUMBEROFLANES - 1:
    currentFloor = player.returnFloorNumber()
    # If the player has not been placed on a floor yet place them on the inputted floor
    if currentFloor == -1:
      player.setFloor(0)
      player.setLane(nextLaneIndex)
    else: # This is not the first floor
      # Check the graph to make sure that the move is possible
      currentLaneIndex = player.returnLaneIndex()
      currentLaneLetter = chr(ord('a') + currentLaneIndex)
      currentVertexName = currentLaneLetter + str(currentFloor)
      nextLocations = complexMap[currentVertexName]
      nextFloor = currentFloor + 1
      nextLaneLetter = chr(ord('a') + nextLaneIndex)
      locationAim = nextLaneLetter + str(nextFloor)
      # If the inputted location is within the possible next locations the make the move
      if locationAim in nextLocations:
        player.setFloor(nextFloor)
        player.setLane(nextLaneIndex)
      else: # If the location cannot be reached report the error
        error = "location cannot be reached"
  else: # If the lane inputted is not within the range of existing lanes
    error = "lane out of range"

  return player, error

def placePlayerOnMapContent(player, mapContent) -> list:
  """Insert the player as the letter "P" onto the map using the location in the player class"""
  # Get the location of the player
  playerLaneIndex = player.returnLaneIndex()
  playerFloor = player.returnFloorNumber()
  # If the player is on the map
  if playerLaneIndex != -1 and playerFloor != -1:
    # The index of the lane that the player is on is two times the number of the lane
    indexOfLaneToEdit = playerLaneIndex * 2
    lane = mapContent[indexOfLaneToEdit]
    # The index of the floor that the player is on in the lane is two times the number of the floor
    indexOfFloorToEdit = playerFloor * 2
    lane = lane[:indexOfFloorToEdit] + "P" + lane[indexOfFloorToEdit + 1:]

    # Update the old lane with the new lane with the player on it
    mapContent[indexOfLaneToEdit] = lane

  return mapContent

def saveGame(player, mapEdgeList) -> None:
  """Given the current player object and the map save the game into the database"""
  # If the game saves table in the database doesn't exist then create it
  # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
  connection = sqlite3.connect("stealTheSpire.db")
  cursor = connection.cursor()

  cursor.execute("""
  CREATE TABLE IF NOT EXISTS "game_saves" (
    "SaveID" INTEGER NOT NULL,
    "PlayerHP" INTEGER NOT NULL,
    "PlayerMaxHP" INTEGER NOT NULL,
    "Luck" INTEGER NOT NULL,
    "Floor" INTEGER NOT NULL,
    "Lane" INTEGER NOT NULL,
    "Gold" INTEGER NOT NULL,
    "MapEdgeList" VARCHAR(255) NOT NULL,
    PRIMARY KEY("SaveID")
  )""")

  connection.commit()
  connection.close()

  # Get the current number of saves
  # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
  connection = sqlite3.connect("stealTheSpire.db")
  cursor = connection.cursor()

  numberOfSaves = cursor.execute("""
  SELECT
    COUNT("SaveID")
  FROM
    "game_saves";""").fetchall()[0][0]

  connection.commit()
  connection.close()

  # The number of existing saves is also the index of the next save
  saveID = numberOfSaves
  playerHP = player.returnHP()
  playerMaxHP = player.returnMaxHP()
  luck = player.returnLuck()
  floor = player.returnFloorNumber()
  lane = player.returnLaneIndex()
  gold = player.returnGold()
  # The edge list must be made into a string before storage
  mapEdgeListAsString = str(mapEdgeList)

  # Insert the games stats into the save file
  # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
  connection = sqlite3.connect("stealTheSpire.db")
  cursor = connection.cursor()

  cursor.execute("""
  INSERT INTO
    "game_saves" (
      "SaveID",
      "PlayerHP",
      "PlayerMaxHP",
      "Luck",
      "Floor",
      "Lane",
      "Gold",
      "MapEdgeList"
    )
  VALUES
    (
      %s,
      %s,
      %s,
      %s,
      %s,
      %s,
      %s,
      "%s"
    )""" % (saveID, playerHP, playerMaxHP, luck, floor, lane, gold, mapEdgeListAsString))

  connection.commit()
  connection.close()

def loadSave(saveID) -> object:
  """Import and return the save with the save ID inputted"""
  # Create a default player object that will be updated to contain the loaded values
  player = Player({"difficulty": 0})

  # Get the record of the save that has been inputted
  # The following code, which uses connection and cursor followed by the closing of the connection, is repeated a lot as it allows for executing of sql in the database using SQLite3
  connection = sqlite3.connect("stealTheSpire.db")
  cursor = connection.cursor()

  saveRecord = cursor.execute("""
  SELECT
    "PlayerHP",
    "PlayerMaxHP",
    "Luck",
    "Floor",
    "Lane",
    "Gold",
    "MapEdgeList"
  FROM
    game_saves
  WHERE
    SaveID = %s
  """ % str(saveID)).fetchall()[0]

  connection.commit()
  connection.close()

  # Set the attributes that have been imported from the database
  player.setHP(saveRecord[0])
  player.setMaxHP(saveRecord[1])
  player.setLuck(saveRecord[2])
  player.setFloor(saveRecord[3])
  player.setLane(saveRecord[4])
  player.setGold(saveRecord[5])
  # The edge list must be made into a string before storage
  mapEdgeListAsString = saveRecord[6]
  # String must be reformatted before conversion to dictionary type
  mapEdgeListAsString = mapEdgeListAsString.replace("'", '"')
  # Conversion to dictionary
  mapEdgeList = json.loads(mapEdgeListAsString)
  return player, mapEdgeList

def displayScreen(screen, message = None) -> None:
  """Clear the terminal, Display screen followed by any message"""
  os.system("cls")

  for line in screen:
    print(line)

  # If a message exists it will be a list of lines of the message. This may include the previous inputs or errors
  if message:
    for line in message:
      print(line)

def overlay(screen, content: list[str], location) -> list[str]:
  """Overlay "content" on the "screen" in "location" of the format [*line*, *character*]"""
  # Creating variables to decompose and describe the parameters
  firstLineIndex = location[1]
  firstCharacterIndex = location[0]
  numOfLinesInContent = len(content)

  # Variable to be filled with all the lines of the new screen
  newScreen = []

  CurrentIndexOfLineOfContent = 0
  for lineNum, line in enumerate(screen):
    # If line is within the range of needing to overlay, replace the characters that need replacing and increment the "CurrentIndexOfLineOfContent"
    if lineNum >= firstLineIndex and lineNum < firstLineIndex + numOfLinesInContent:
      # Variable to be filled with all the characters of the new line
      contentLine = content[CurrentIndexOfLineOfContent]
      newLine = createNewLine(line, contentLine, firstCharacterIndex)
      newScreen.append(newLine)

      CurrentIndexOfLineOfContent += 1
    else:
      newScreen.append(line)

  return newScreen

def createNewLine(line, contentLine, firstCharacterIndex) -> str:
  """Overlay "contentLine" onto "line" starting from "firstCharacterIndex" """
  numOfCharactersInCurrentLineOfContent = len(contentLine)

  # Variable to be filled with all the characters of the new line
  newLine = []

  CurrentIndexOfCharacterOfContent = 0
  for characterIndex, character in enumerate(line):
    # If characterIndex is within the range of needing to overlay, append the overlay to the new line and increment the "CurrentIndexOfCharacterOfContent". Otherwise append the current character.
    if characterIndex >= firstCharacterIndex and characterIndex < firstCharacterIndex + numOfCharactersInCurrentLineOfContent:
      currentCharacter = contentLine[CurrentIndexOfCharacterOfContent]
      newLine.append(currentCharacter)

      CurrentIndexOfCharacterOfContent += 1
    else:
      newLine.append(character)
  # Create a sting of the new line characters and add this to the new screen
  joinedNewLine = "".join(newLine)
  return joinedNewLine

def calculateCentredTopLeft(contentLength, topLeft, topRight) -> list[int]:
  """Given the "contentLength", the original "topLeft" and original "topRight" calculate where the new top left should be to centre the content"""
  # Using the top left and right find the point at which the middle of the content will lie
  leftBound = topLeft[0]
  rightBound = topRight[0]
  midpoint = (leftBound + rightBound) // 2
  halfOfContentLength = contentLength / 2
  # Subtract the length of half of the content from the midpoint so that when it is overlaid it the centres will be lined up
  newLeftBound = midpoint - halfOfContentLength
  roundedNewLeftBound = int(newLeftBound)
  # Create the new top left from the new left bound and the old line number
  lineNumber = topLeft[1]
  newTopLeft = [roundedNewLeftBound, lineNumber]

  return newTopLeft

def createMenu() -> list[str]:
  """Return a list of each line of main menu."""
  menuList = [
    "Main Menu",
    "",
    "1 - Start Run",
    "2 - Continue Run",
    "3 - Change Settings",
    "4 - Review Previous Runs",
    "5 - Close Game",
    "",
    "What would you like to do?"
  ]
  return menuList
# The game function is incomplete as I ran out of time

def main() -> None:
  """The game"""
  # Create the default settings
  settings = {
    "difficulty" : 1,
  }
  loadedGame = None

  # Variable for where the menu

  gameExited = False
  while gameExited == False:
    # Display the menu
    # NOTE: the report stops here, so the rest of this loop was never written.
    # This "pass" was added so that the file can be opened by Python.
    pass

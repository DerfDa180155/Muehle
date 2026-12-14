import pygame

import Muehle
import Button

class main:
    def __init__(self):
        pygame.init()
        pygame.display.init()

        pygame.display.gl_set_attribute(pygame.GL_ACCELERATED_VISUAL, 0)
        pygame.display.gl_set_attribute(pygame.GL_DOUBLEBUFFER, 1)

        self.windowWidth = 1500
        self.windowHeight = 1500

        self.screen = pygame.display.set_mode((self.windowWidth, self.windowHeight), pygame.GL_DOUBLEBUFFER | pygame.RESIZABLE)
        pygame.display.set_caption("Muehle by David Derflinger")

        self.clock = pygame.time.Clock()
        self.running = True

        self.menu = "main"

        self.muehle = Muehle.Muehle()

        self.mainButtons = [Button.Button(self.screen, 150, 250, 1200, 200, (125, 90, 51), "Singleplayer"),
                            Button.Button(self.screen, 150, 600, 1200, 200, (125, 90, 51), "Multiplayer"),
                            Button.Button(self.screen, 150, 950, 1200, 200, (125, 90, 51), "Quit")]
        self.playerButtons = []
        self.gameOverButtons = [Button.Button(self.screen, 500, 725, 500, 100, (125, 90, 51), "PlayAgain"),
                                Button.Button(self.screen, 500, 600, 500, 100, (125, 90, 51), "MainMenu")]


        self.backgroundColor = (133, 101, 66)
        self.headingColor = (82, 55, 26)
        self.baseColor = (102, 69, 32)

        self.run()

    def run(self):
        oldMousePressed = pygame.mouse.get_pressed()
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: # Quit the Game
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE: # Quit the Game
                        if self.menu == "main":
                            self.running = False
                        elif self.menu in ["singleplayer", "multiplayer"]:
                            self.menu = "main"
                    elif event.key == pygame.K_SPACE:
                        if self.menu == "main":
                            self.muehle.reset()
                            self.menu = "singleplayer"

            self.windowWidth = self.screen.get_width()
            self.windowHeight = self.screen.get_height()

            self.screen.fill(self.backgroundColor)

            mx, my = pygame.mouse.get_pos()
            mousePressed = pygame.mouse.get_pressed()
            mousePressedUp = []
            mousePressedDown = []
            for i in range(len(mousePressed)):
                mousePressedUp.append(not mousePressed[i] and oldMousePressed[i])
                mousePressedDown.append(mousePressed[i] and not oldMousePressed[i])

            oldMousePressed = mousePressed

            match self.menu:
                case "main":
                    font = pygame.font.Font(pygame.font.get_default_font(), 100)
                    text = font.render("Mühle", True, self.headingColor)
                    newRect = text.get_rect()
                    newRect.centerx = self.windowWidth/2
                    newRect.centery = 100
                    self.screen.blit(text, newRect)

                    for button in self.mainButtons:
                        button.draw(textColor=self.headingColor)

                        if button.clicked(mx, my, mousePressedUp):
                            match button.onClick:
                                case "Singleplayer":
                                    self.muehle.reset()
                                    self.menu = "singleplayer"
                                case "Multiplayer":
                                    self.muehle.reset()
                                    self.menu = "multiplayer"
                                case "Quit":
                                    self.running = False
                case "singleplayer":
                    font = pygame.font.Font(pygame.font.get_default_font(), 70)
                    text = font.render("Singleplayer", True, self.headingColor)
                    newRect = text.get_rect()
                    newRect.centerx = self.windowWidth / 2
                    newRect.centery = 70
                    self.screen.blit(text, newRect)

                    self.drawInfoText(self.menu)
                    positions = self.drawBoard(200, 150, 1100, 1100)
                    positionList = [
                        (0, 0), (0, 6), (0, 12),
                        (2, 2), (2, 6), (2, 10),
                        (4, 4), (4, 6), (4, 8),
                        (6, 0), (6, 2), (6, 4), (6, 8), (6, 10), (6, 12),
                        (8, 4), (8, 6), (8, 8),
                        (10, 2), (10, 6), (10, 10),
                        (12, 0), (12, 6), (12, 12)
                    ]

                    if self.muehle.gameOver:
                        self.drawGameOver()

                        for button in self.gameOverButtons:
                            button.draw()
                            if button.clicked(mx=mx, my=my, mouseClick=mousePressedUp):
                                match button.onClick:
                                    case "PlayAgain":
                                        self.muehle.reset()
                                    case "MainMenu":
                                        self.menu = "main"

                    self.playerButtons = []
                    counter = 0
                    for position in positions:
                        self.playerButtons.append(Button.Button(self.screen, position[0], position[1], position[2]-position[0], position[3]-position[1], (255,255,255), str(counter)))
                        counter += 1

                    for button in self.playerButtons:
                        if button.clicked(mx=mx, my=my, mouseClick=mousePressedUp):
                            temp = self.muehle.playerTurn
                            self.muehle.update(positionList[int(button.onClick)][1], positionList[int(button.onClick)][0])
                            if temp != self.muehle.playerTurn:
                                self.muehle.calcBotMove()
                            print(button.onClick)
                case "multiplayer":
                    font = pygame.font.Font(pygame.font.get_default_font(), 70)
                    text = font.render("Multiplayer", True, self.headingColor)
                    newRect = text.get_rect()
                    newRect.centerx = self.windowWidth / 2
                    newRect.centery = 70
                    self.screen.blit(text, newRect)

                    self.drawInfoText(self.menu)
                    positions = self.drawBoard(200, 150, 1100, 1100)
                    positionList = [
                        (0, 0), (0, 6), (0, 12),
                        (2, 2), (2, 6), (2, 10),
                        (4, 4), (4, 6), (4, 8),
                        (6, 0), (6, 2), (6, 4), (6, 8), (6, 10), (6, 12),
                        (8, 4), (8, 6), (8, 8),
                        (10, 2), (10, 6), (10, 10),
                        (12, 0), (12, 6), (12, 12)
                    ]

                    if self.muehle.gameOver:
                        self.drawGameOver()

                        for button in self.gameOverButtons:
                            button.draw()
                            if button.clicked(mx=mx, my=my, mouseClick=mousePressedUp):
                                match button.onClick:
                                    case "PlayAgain":
                                        self.muehle.reset()
                                    case "MainMenu":
                                        self.menu = "main"

                    self.playerButtons = []
                    counter = 0
                    for position in positions:
                        self.playerButtons.append(Button.Button(self.screen, position[0], position[1], position[2]-position[0], position[3]-position[1], (255, 255, 255), str(counter)))
                        counter += 1

                    for button in self.playerButtons:
                        if button.clicked(mx=mx, my=my, mouseClick=mousePressedUp):
                            self.muehle.update(positionList[int(button.onClick)][1], positionList[int(button.onClick)][0])
                            print(button.onClick)

            pygame.display.flip()
            self.clock.tick(60)

    def drawBoard(self, posX, posY, sizeX, sizeY):
        lenX = len(self.muehle.board[0])
        lenY = len(self.muehle.board)

        positions = []

        for y in range(len(self.muehle.board)):
            for x in range(len(self.muehle.board[y])):
                color = self.baseColor

                oneX = int(sizeX/lenX)
                oneY = int(sizeY/lenY)

                curX = posX + x * oneX
                curY = posY + y * oneY

                thickness = int(oneX/4)

                match self.muehle.board[y][x]:
                    case "o":
                        pygame.draw.circle(self.screen, color, (curX+(oneX/2), curY+(oneY/2)), oneX/2)
                        positions.append([curX, curY, curX+oneX, curY+oneY])
                    case "-":
                        pygame.draw.rect(self.screen, color, (curX-1, curY+(oneY/2)-(thickness/2), oneX+2, thickness))
                    case "|":
                        pygame.draw.rect(self.screen, color, (curX+(oneX/2)-(thickness/2), curY-1, thickness, oneY+2))
                    case "w" | "ws" | "b" | "bs":
                        positions.append([curX, curY, curX + oneX, curY + oneY])


        for y in range(len(self.muehle.board)):
            for x in range(len(self.muehle.board[y])):
                oneX = int(sizeX/lenX)
                oneY = int(sizeY/lenY)

                curX = posX + x * oneX
                curY = posY + y * oneY

                match self.muehle.board[y][x]:
                    case "w":
                        color = (255, 255, 255)
                        pygame.draw.circle(self.screen, color, (curX+(oneX/2), curY+(oneY/2)), oneX/1.5)
                    case "ws":
                        color = (255, 255, 2)
                        pygame.draw.circle(self.screen, color, (curX+(oneX/2), curY+(oneY/2)), oneX/1.5)
                    case "b":
                        color = (10, 10, 10)
                        pygame.draw.circle(self.screen, color, (curX+(oneX/2), curY+(oneY/2)), oneX/1.5)
                    case "bs":
                        color = (10, 10, 100)
                        pygame.draw.circle(self.screen, color, (curX+(oneX/2), curY+(oneY/2)), oneX/1.5)

        return positions

    def drawInfoText(self, mode):
        font = pygame.font.Font(pygame.font.get_default_font(), 70)

        displayText = ""
        if mode == "singleplayer":
            displayText = "your turn\n"
            if self.muehle.takeMove:
                displayText += "take a piece\n"
                if self.muehle.phase == 0:
                    displayText += "white: " + str(9-self.muehle.playerPieceCounterTotal[0]) + " black: " + str(9-self.muehle.playerPieceCounterTotal[1])
                else:
                    displayText += "white: " + str(self.muehle.playerPieceCounter[0]) + " black: " + str(self.muehle.playerPieceCounter[1])
            else:
                if self.muehle.phase == 0:
                    displayText += "place a piece\n"
                    displayText += "white: " + str(9-self.muehle.playerPieceCounterTotal[0]) + " black: " + str(9-self.muehle.playerPieceCounterTotal[1])
                else:
                    displayText += "move a piece\n"
                    displayText += "white: " + str(self.muehle.playerPieceCounter[0]) + " black: " + str(self.muehle.playerPieceCounter[1])
        else:
            if self.muehle.playerTurn == "w":
                displayText = "whites turn\n"
            else:
                displayText = "blacks turn\n"

            if self.muehle.takeMove:
                displayText += "take a piece\n"
                if self.muehle.phase == 0:
                    displayText += "white: " + str(9-self.muehle.playerPieceCounterTotal[0]) + " black: " + str(9-self.muehle.playerPieceCounterTotal[1])
                else:
                    displayText += "white: " + str(self.muehle.playerPieceCounter[0]) + " black: " + str(self.muehle.playerPieceCounter[1])
            else:
                if self.muehle.phase == 0:
                    displayText += "place a piece\n"
                    displayText += "white: " + str(9-self.muehle.playerPieceCounterTotal[0]) + " black: " + str(9-self.muehle.playerPieceCounterTotal[1])
                else:
                    displayText += "move a piece\n"
                    displayText += "white: " + str(self.muehle.playerPieceCounter[0]) + " black: " + str(self.muehle.playerPieceCounter[1])

        text = font.render(displayText, True, self.headingColor)
        newRect = text.get_rect()
        newRect.centerx = self.windowWidth / 2
        newRect.centery = self.windowHeight - 100
        self.screen.blit(text, newRect)

    def drawGameOver(self):
        font = pygame.font.Font(pygame.font.get_default_font(), 70)

        pygame.draw.rect(self.screen, self.baseColor, (self.windowWidth/4, self.windowHeight/4, self.windowWidth/2, self.windowHeight/3))

        displayText = "Game Over"

        if self.muehle.playerPieceCounter[1] <= 3:
            displayText += "\nWhite Wins"
        else:
            displayText += "\nBlack Wins"

        text = font.render(displayText, True, self.headingColor)
        newRect = text.get_rect()
        newRect.centerx = self.windowWidth / 2
        newRect.centery = self.windowHeight / 3
        self.screen.blit(text, newRect)


if __name__ == "__main__":
    main()

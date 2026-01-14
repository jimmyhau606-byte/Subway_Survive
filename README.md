#Subway_Survive
    Inspired by the classic Pacman game, Subway_Survive is a puzzle game where players have to navigate their way around Hong Kong MTR map with the goal of reaching all MTR stations 
    while avoid getting hit by the trains that are coming after the players!

#Link to Video trailer
    https://youtu.be/5VqGfMzNo2c

#Link to Demo Video
    https://youtu.be/ASG-atZxIBg

#Device Requirements
    1. Latest version of python
    2. Desktop or Laptop
    3. A well connected network


#How to run the game
    1. Download the files
    2. Open a new terminal
    3. Make sure the tab is enlarged to the full size
    4. type in 'python game.py' and press enter


#Game Controls
    -Arrow keys: for up/down/left/right movements. Note that each click represent one tile of movement so player will 
    need to press the arrow key multiple times to move continuously.

    -Backspace key: 
    1. At the start/end point of some station lines, there is a port that you can travel between MTR lines with transportation Bus/Airplane/Ship
       marked on the map by B/A/S respectively. To access these transports, players will need to arrive the ports that have the marks B/A/S, and then press backspace key
       to enter. When travelled to player's designated ports, press backspace key again to exit it. Note that there will be no trains when players are on the transport.

    2. At Disneyland Station, press the backspace key to see magic! -- which is, to teleport to a random station.

    -"q": To exit the game


#Game Flow
    1. The game will start immediately after the player entered start in the main menu
    2. The player will start at the HKU station and the goal is to reach all MTR stations once.
    3. Once player have reached a station, the station will turn from an empty square to a black square.
    4. There will be one train per MTR line. The player will lose one life if the player got ran over by the train. 
    5. The death position will be marked on the map by a red 'x'.


#Frequently Asked Questions
    Q: I can't move upwards/downwards even if the position I want to move to isn't out of bounds. Is it a bug?
    A: Try to move to the right/left for one more tile and then move upwards. The player 👨 and train 🚃 emoji take two characters 
        instead of one so that it may cause some trouble.

    Q: Why the empty square does not turn black when I passed the station?
    A: Again, try to move to the right/left for one more tile and it should become a black square.

    Q: Is it my illusion or is the train moving faster when I am moving?
    A: Yes, the train may be travelling in a higher speed when the player move, especially if he/she hold down the arrow keys. 
       This is a game mechanic to prevent the players from outspeeding the trains to retain the involvement of the player.

    Q: Why can't I run the game and it keeps saying please enlarge window??? Is it a bug??
    A: No, it is not a bug. Make sure the workspace is enlarged to the full size, including closing the side menu bar and click
       full screen on the top right corner of edstem. If it still can't run, try pressing F11 to further enlarge the tab.


Enjoy the game!

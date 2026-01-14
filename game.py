#import os enables you to use more colors other than the original 8 colors provided by the curses library itself
import os
os.environ['TERM'] = 'xterm-256color'

#random is imported to randomize where the player will go when the player reaches the disneyland station and presses backspace key
import random

import time

import curses
from curses import wrapper
#curses incorporates a screen onto the terminal such that a coordinate system can be used to draw on anywhere on the screen
#stdscr refers to the screen

stdscr = curses.initscr()
curses.start_color()
curses.use_default_colors()

#initialize color pairs using curses.init_pair(id, foreground color, background color)
color_red = 196
color_gray = 244
color_green = 22
color_cyan = 6
color_blue =33
color_magenta = 5
color_black = 0
color_darkyellow=130
color_orange=208
color_lightblue=74
color_lightgreen=120
color_beige = 223
color_pink= 218
color_purple=128

curses.init_pair(1, color_red, -1)
curses.init_pair(2, color_gray, -1)
curses.init_pair(3, color_green, -1)
curses.init_pair(4, color_cyan, -1)
curses.init_pair(5, color_blue, -1)
curses.init_pair(6, color_magenta, -1)
curses.init_pair(7, color_black, -1)
curses.init_pair(8, color_darkyellow, -1)
curses.init_pair(9, color_orange, -1)
curses.init_pair(10, color_lightblue, -1)
curses.init_pair(11, color_lightgreen, -1)
curses.init_pair(12, color_beige, -1)
curses.init_pair(13, color_pink, -1)
curses.init_pair(14, color_purple, -1)

#giving variable to the color pairs so that it is convenient to use color pairs or else you will need to type curses.color_pair(x) every time
Red, Gray, Green, Cyan, Blue, Magenta, Black, DarkYellow, Orange, lightblue, lightgreen, Beige, Pink, Purple = [curses.color_pair(i) for i in range(1,15)]


def drawing_horizontally(start, end, y, color, line):
    for i in range(start,end+1):
        stdscr.addstr(y,i, "─", color)
        line.append((i, y))

#this function also draws straight lines horizontally, but this wouldn't append coordinate of the lines. It can be used as drawing horizontal lines such as boundaries and travel routes for transportation.
def drawing_horizontally_without_appending(start, end, y, color):
    for i in range(start,end+1):
        stdscr.addstr(y,i, "─", color)

#this function draws horizontal lines on every other x coordinate while appending the coordinates to the path of airplane/ship/bus. This helps drawing horizontal dotted lines.
def drawing_horizontallyzip(start, end, y, color, line):
    for i in range(start, end+1):
        if i%2:
            stdscr.addstr(y, i, "┄", color)
        coor_adding(i, y, line)

#this function draws striaght lines vertically, while appending the coordinate of the lines to different MTR lines, which is a list.
def drawing_vertically(start, end, x, color, line):
    for i in range(start, end+1):
        stdscr.addstr(i, x, "│", color)
        line.append((x, i))

#this function also draws straight lines vertically, but this wouldn't append coordinate of the lines. It can be used as drawing vertical lines such as boundaries and travel routes for transportation.
def drawing_vertically_without_appending(start, end, x, color):
    for i in range(start,end+1):
        stdscr.addstr(i,x, "│", color)

#this function draws vertical lines on every other y coordinate while appending the coordinates to the path of airplane/ship/bus. This helps drawing vertical dotted lines.
def drawing_verticallyzip(start, end, x, color, line):
    for i in range(start,end+1):
        if i%2:
            stdscr.addstr(i,x, "┊", color)
        coor_adding(x, i, line)

def coor_adding(x, y, line):
    line.append((x, y))
    return

############################################################################   DATA FUNCTIONS   ##################################################################################################
def Draw_Island_Line(Island_Line):
    drawing_horizontally(40, 103, 28, Blue, Island_Line)

def Draw_Kwun_Tong_Line(Kwun_Tong_Line):
    stdscr.addstr(15,60,'╭',Green)
    coor_adding(60, 15, Kwun_Tong_Line)
    drawing_horizontally(61, 84, 15, Green, Kwun_Tong_Line)
    stdscr.addstr(15, 85, '╮', Green)
    coor_adding(85, 15, Kwun_Tong_Line)
    drawing_vertically(16, 20, 60, Green, Kwun_Tong_Line)
    drawing_vertically(16, 22, 85, Green, Kwun_Tong_Line)
    stdscr.addstr(23,85,'╰',Green)
    coor_adding(85, 23, Kwun_Tong_Line)
    drawing_horizontally(86, 91, 23, Green, Kwun_Tong_Line)

def Draw_Tusen_Wan_Line(Tusen_Wan_Line):
    drawing_horizontally(25, 58, 15, Red, Tusen_Wan_Line)
    stdscr.addstr(15,59,'╮',Red)
    coor_adding(59, 15, Tusen_Wan_Line)
    drawing_vertically(16, 26, 59, Red, Tusen_Wan_Line)
    stdscr.addstr(27, 59, '╯', Red)
    coor_adding(59, 27, Tusen_Wan_Line)
    drawing_horizontally(53, 58, 27, Red, Tusen_Wan_Line)

def Draw_Tseung_Kwan_O_Line(Tseung_Kwan_O_Line):
    drawing_horizontally(81, 85, 27, Purple, Tseung_Kwan_O_Line)
    stdscr.addstr(27, 85, '╯', Purple)
    coor_adding(85, 27, Tseung_Kwan_O_Line)
    drawing_vertically(25, 26, 85, Purple, Tseung_Kwan_O_Line)
    stdscr.addstr(24, 85, '╭', Purple)
    coor_adding(85, 24, Tseung_Kwan_O_Line)
    drawing_horizontally(86, 100, 24, Purple, Tseung_Kwan_O_Line)
    drawing_horizontally(100, 107, 22, Purple, Tseung_Kwan_O_Line)
    drawing_vertically(22, 25, 100, Purple, Tseung_Kwan_O_Line)
    stdscr.addstr(22, 100, '╭',Purple)
    coor_adding(100, 22, Tseung_Kwan_O_Line)
    stdscr.addstr(25, 100, '╰',Purple)
    coor_adding(100, 25, Tseung_Kwan_O_Line)
    drawing_horizontally(101,103,25,Purple, Tseung_Kwan_O_Line)

def Draw_Tung_Chung_Line(Tung_Chung_Line):
    drawing_horizontally(35, 44, 16, Orange, Tung_Chung_Line)
    stdscr.addstr(16, 34, '╭', Orange)
    coor_adding(34, 16, Tung_Chung_Line)
    stdscr.addstr(16, 44, '╮', Orange)
    coor_adding(44, 16, Tung_Chung_Line)
    drawing_vertically(17, 25, 44, Orange, Tung_Chung_Line)
    drawing_vertically(17, 25, 34, Orange, Tung_Chung_Line)
    stdscr.addstr(26, 34, '╯', Orange)
    coor_adding(34, 26, Tung_Chung_Line)
    stdscr.addstr(26, 44, '╰', Orange)
    coor_adding(44, 26, Tung_Chung_Line)
    drawing_horizontally(45, 51, 26, Orange, Tung_Chung_Line)
    drawing_horizontally(26, 33, 26, Orange, Tung_Chung_Line)

def Draw_Disneyland_Resort_Line(Disneyland_Resort_Line):
    drawing_horizontally(35, 39, 25, Pink, Disneyland_Resort_Line)
    stdscr.addstr(25, 40, '🏰')
    coor_adding(40, 25, Disneyland_Resort_Line)

def Draw_Tuen_Ma_Line(Tuen_Ma_Line):
    drawing_vertically(15, 20, 45, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(14, 45, '╮', DarkYellow)
    coor_adding(45, 14, Tuen_Ma_Line)
    stdscr.addstr(21, 45, '╰', DarkYellow)
    coor_adding(45, 21, Tuen_Ma_Line)
    drawing_horizontally(46, 53, 21, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(21, 54, '╮', DarkYellow)
    coor_adding(54, 21, Tuen_Ma_Line)
    drawing_vertically(22, 24, 54, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(25, 54, '╰', DarkYellow)
    coor_adding(54, 25, Tuen_Ma_Line)
    drawing_horizontally(55, 78, 25, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(25, 79, '╯', DarkYellow)
    coor_adding(79, 25, Tuen_Ma_Line)
    drawing_vertically(14, 24, 79, DarkYellow, Tuen_Ma_Line)
    drawing_horizontally(26, 44, 14, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(14, 24, '╰', DarkYellow)
    coor_adding(24, 14, Tuen_Ma_Line)
    drawing_vertically(6, 13, 24, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(5, 24, '╮', DarkYellow)
    coor_adding(24, 5, Tuen_Ma_Line)
    drawing_horizontally(11, 23, 5, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(5, 11, '╭', DarkYellow)
    coor_adding(11, 5, Tuen_Ma_Line)
    drawing_vertically(6, 13, 11, DarkYellow, Tuen_Ma_Line)
    drawing_vertically(6, 13, 11, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(13, 79, '╮', DarkYellow)
    coor_adding(79, 13, Tuen_Ma_Line)
    drawing_horizontally(69, 78, 13, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(13, 68, '╰', DarkYellow)
    coor_adding(68, 13, Tuen_Ma_Line)
    drawing_vertically(11, 11, 68, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(10, 68, '╭', DarkYellow)
    coor_adding(68, 10, Tuen_Ma_Line)
    drawing_horizontally(69, 81, 10, DarkYellow, Tuen_Ma_Line)
    drawing_vertically(6, 10, 82, DarkYellow, Tuen_Ma_Line)
    stdscr.addstr(10, 82, '╯', DarkYellow)
    coor_adding(82, 10, Tuen_Ma_Line)
    stdscr.addstr(6, 82, '╭', DarkYellow)
    coor_adding(82, 6, Tuen_Ma_Line)
    drawing_horizontally(83, 95, 6, DarkYellow, Tuen_Ma_Line)

def Draw_East_Rail_Line(East_Rail_Line):
    drawing_horizontally(61, 66, 27, lightblue, East_Rail_Line)
    stdscr.addstr(27, 67, '╯', lightblue)
    coor_adding(67, 27, East_Rail_Line)
    drawing_vertically(5, 26, 67, lightblue, East_Rail_Line)
    stdscr.addstr(4, 67, '╮', lightblue)
    coor_adding(67, 4, East_Rail_Line)
    drawing_horizontally(46, 66, 4, lightblue, East_Rail_Line)
    drawing_vertically(3, 3, 55, lightblue, East_Rail_Line)
    drawing_vertically(3, 3, 46, lightblue, East_Rail_Line)
    stdscr.addstr(4, 46, '╰',lightblue)
    coor_adding(46, 4, East_Rail_Line)
    drawing_horizontally(47, 54, 2, lightblue, East_Rail_Line)

def Draw_South_Island_Line(South_Island_Line):
    stdscr.addstr(29, 61, '╮', lightgreen)
    coor_adding(61, 29, South_Island_Line)
    drawing_horizontally(57, 60, 29, lightgreen, South_Island_Line)
    drawing_vertically(30, 33, 61, lightgreen, South_Island_Line)
    stdscr.addstr(34, 61, '╯', lightgreen)
    coor_adding(61, 34, South_Island_Line)
    drawing_horizontally(54, 60, 34, lightgreen, South_Island_Line)
    stdscr.addstr(34, 53, '╭', lightgreen)
    coor_adding(53, 34, South_Island_Line)
    stdscr.addstr(35, 53, '╯', lightgreen)
    coor_adding(53, 35, South_Island_Line)
    drawing_horizontally(45, 52, 35, lightgreen, South_Island_Line)

def Draw_North_Island_Line(North_Island_Line):
    drawing_horizontally(42, 43, 29, Beige, North_Island_Line)
    stdscr.addstr(29, 41, '╭', Beige)
    coor_adding(41, 29, North_Island_Line)
    drawing_vertically(30, 32, 41, Beige, North_Island_Line)
    stdscr.addstr(33, 41, '╰', Beige)
    coor_adding(41, 33, North_Island_Line)
    drawing_horizontally(42, 56, 33, Beige, North_Island_Line)

def Draw_Northern_Link_Line(Northern_Link_Line):
    drawing_horizontally(25, 49, 8, Magenta, Northern_Link_Line)
    stdscr.addstr(8, 50, '╯', Magenta)
    coor_adding(50, 8, Northern_Link_Line)
    drawing_vertically(5, 7, 50, Magenta, Northern_Link_Line)

def Draw_Airplane_Ship_Bus(Airplane_Ship_Bus):
    stdscr.addstr(15,11,'╧',Gray)
    drawing_verticallyzip(16,34,11,Gray, Airplane_Ship_Bus)
    stdscr.addstr(26,11,'╠',Gray)
    coor_adding(11, 26, Airplane_Ship_Bus)
    stdscr.addstr(35,11,'╚',Gray)
    coor_adding(11, 35, Airplane_Ship_Bus)
    drawing_horizontallyzip(12,23,26,Gray, Airplane_Ship_Bus)
    drawing_horizontallyzip(12,42,35,Gray, Airplane_Ship_Bus)
    stdscr.addstr(26,24,'╟',Gray)
    stdscr.addstr(35,43,'╟',Gray)

    stdscr.addstr(6,97,'╢',Gray)
    drawing_horizontallyzip(98,106,6,Gray, Airplane_Ship_Bus)
    stdscr.addstr(6,107,'╗',Gray)
    coor_adding(107, 6, Airplane_Ship_Bus)
    drawing_verticallyzip(7,20,107,Gray, Airplane_Ship_Bus)
    stdscr.addstr(21,107,'╤',Gray)

    stdscr.addstr(25,105,'╢',Gray)
    drawing_horizontallyzip(106,108,25,Gray, Airplane_Ship_Bus)
    stdscr.addstr(25,109,'╗',Gray)
    coor_adding(109, 25, Airplane_Ship_Bus)
    stdscr.addstr(26,109,'┊',Gray)
    coor_adding(109, 26, Airplane_Ship_Bus)
    stdscr.addstr(27,109,'┊',Gray)
    coor_adding(109, 27, Airplane_Ship_Bus)
    stdscr.addstr(28,109,'╝',Gray)
    coor_adding(109, 28, Airplane_Ship_Bus)
    drawing_horizontallyzip(106,108,28,Gray, Airplane_Ship_Bus)
    stdscr.addstr(28,105,'╢',Gray)

def game_setup(Island_Line, Kwun_Tong_Line, Tusen_Wan_Line, Tseung_Kwan_O_Line, 
    Tung_Chung_Line, Tuen_Ma_Line, Disneyland_Resort_Line, East_Rail_Line, South_Island_Line, North_Island_Line, Northern_Link_Line, Airplane_Ship_Bus):
    Draw_Island_Line(Island_Line)
    Draw_Kwun_Tong_Line(Kwun_Tong_Line)
    Draw_Tusen_Wan_Line(Tusen_Wan_Line)
    Draw_Tseung_Kwan_O_Line(Tseung_Kwan_O_Line)
    Draw_Tung_Chung_Line(Tung_Chung_Line)
    Draw_Tuen_Ma_Line(Tuen_Ma_Line)
    Draw_Disneyland_Resort_Line(Disneyland_Resort_Line)
    Draw_East_Rail_Line(East_Rail_Line)
    Draw_South_Island_Line(South_Island_Line)
    Draw_North_Island_Line(North_Island_Line)
    Draw_Northern_Link_Line(Northern_Link_Line)
    Draw_Airplane_Ship_Bus(Airplane_Ship_Bus)

    for x,y in Squares:
        stdscr.addstr(y, x, '▢')
###################################################################################   END OF DATA FUNCTIONS   ######################################################################################    

#To draw the frame in the main menu and how to play page
def frame(y_start, y_end, x_start, x_end):
    stdscr.addstr(y_start, x_start, "┏" + "━" * (x_end - x_start - 1) + "┓")
    stdscr.addstr(y_end, x_start, "┗" + "━" * (x_end - x_start - 1) + "┛")

    for y in range(y_start + 1, y_end):
        stdscr.addstr(y, x_start, "┃") 
        stdscr.addstr(y, x_end, "┃")


##################################################################################   DATA   ##########################################################################################################
Island_train = [(40, 28), (41, 28), (42, 28), (43, 28), (44, 28), (45, 28), (46, 28), (47, 28), (48, 28), (49, 28), (50, 28), (51, 28), (52, 28), (53, 28), (54, 28), (55, 28), (56, 28), (57, 28), (58, 28),
    (59, 28), (60, 28), (61, 28), (62, 28), (63, 28), (64, 28), (65, 28), (66, 28), (67, 28), (68, 28), (69, 28), (70, 28), (71, 28), (72, 28), (73, 28), (74, 28), (75, 28), (76, 28), (77, 28), (78, 28),
    (79, 28), (80, 28), (81, 28), (82, 28), (83, 28), (84, 28), (85, 28), (86, 28), (87, 28), (88, 28), (89, 28), (90, 28), (91, 28), (92, 28), (93, 28), (94, 28), (95, 28), (96, 28), (97, 28), (98, 28),
    (99, 28), (100, 28), (101, 28), (102, 28), (103, 28)][::-1]

Kwun_Tong_train = [(60, 21), (60, 20), (60, 19), (60, 18), (60, 17), (60, 16), (60, 15), (61, 15), (62, 15), (63, 15), (64, 15),(65, 15), (66, 15), (67, 15), (68, 15), (69, 15), (70, 15), (71, 15), (72, 15), (73, 15), (74, 15), (75, 15), (76, 15), (77, 15), (78, 15),
    (79, 15), (80, 15), (81, 15), (82, 15), (83,15), (84, 15), (85, 15), (85, 16), (85, 17), (85, 18), (85, 19), (85, 20), (85, 21), (85, 22), (85, 23), 
    (86, 23), (87, 23), (88, 23), (89, 23), (90, 23), (91, 23)]

Tusen_Wan_train = [(25, 15), (26, 15), (27, 15), (28, 15), (29, 15), (30, 15), (31, 15), (32, 15), (33, 15), (34, 15), (35, 15), (36, 15), (37, 15), (38, 15), (39, 15), (40, 15), (41, 15), (42, 15), 
    (43, 15), (44, 15), (45, 15), (46, 15), (47, 15), (48, 15), (49, 15), (50, 15), (51, 15), (52, 15), (53, 15), (54, 15), (55, 15), (56, 15), (57, 15), (58, 15), (58, 16), (58, 17), (58, 18), 
    (58, 19), (58, 20), (58, 21), (58, 22), (58, 23), (58, 24), (58, 25), (58, 26), (58, 27), (57, 27), (56, 27), (55, 27), (54, 27), (53, 27), (52, 27)]

Tseung_Kwan_O_train = [(81, 27), (82, 27), (83, 27), (84, 27), (85, 27), (85, 26), (85, 25), (85, 24), (86, 24), (87, 24), (88, 24), (89, 24), (90, 24), (91, 24), (92, 24), (93, 24), (94, 24), 
(95, 24), (96, 24), (97, 24), (98, 24), (99, 24), (100,24), (100, 23), (100, 22), (101, 22), (102, 22), (103, 22), (104, 22), (105, 22), (106, 22), (107, 22), (106, 22), (105, 22), (104, 22), (103, 22), (102, 22), (101, 22), 
(100, 22), (100, 23), (100, 24), (100, 25), (101, 25), (102, 25), (103, 25)]

Tung_Chung_train = [(26, 26), (27, 26), (28, 26), (29, 26), (30, 26), (31, 26), (32, 26), (33, 26), (34, 26), (34, 25), (34, 24), (34, 23), (34, 22), (34, 21), (34, 20), (34, 19), (34, 18), (34, 17), 
(34, 16), (35, 16), (36, 16), (37, 16), (38, 16), (39, 16), (40, 16), (41, 16), (42, 16), (43, 16), (43, 17), (43, 18), (43, 19), (43, 20), (43, 21), (43, 22), (43, 23), (43, 24), (43, 25), 
(43, 26), (44, 26), (45, 26), (46, 26), (47, 26), (48, 26), (49, 26), (50, 26), (51, 26)]

East_Rail_train = [(55, 3), (55, 2), (54, 2), (53, 2), (52, 2), (51, 2), (50, 2), (49, 2), (48, 2), (47, 2), (46, 2), (46,3), (46, 4), (47, 4), (48, 4), (49, 4), (50, 4), (51, 4), (52, 4), (53, 4), (54, 4), (55, 4), (56, 4), (57, 4), (58, 4), (59, 4), (60, 4), (61, 4), (62, 4), (63, 4), (64, 4), (65, 4), 
(66, 4), (66, 5), (66, 6), (66, 7), (66, 8), (66, 9), (66, 10), (66, 11), (66, 12), (66, 13), (66, 14), (66, 15), (66, 16), (66, 17), (66, 18), (66, 19), (66, 20), (66, 21), (66, 22), 
(66, 23), (66, 24), (66, 25), (66, 26), (66, 27), (65, 27), (64, 27), (63, 27), (62, 27), (61, 27), (60, 27)]

Tuen_Ma_train = [(11, 14), (11, 13), (11, 12), (11, 11), (11, 10), (11, 9), (11, 8), (11, 7), (11, 6), (11, 5), (12, 5), (13, 5), (14, 5), (15, 5), (16, 5), (17, 5), (18, 5), 
(19, 5), (20, 5), (21, 5), (22, 5), (23, 5), (24, 5), (24, 6), (24, 7), (24, 8), (24, 9), (24, 10), (24, 11), (24, 12), (24, 13), (24, 14), (26, 14), (27, 14), (28, 14), 
(29, 14), (30, 14), (31, 14), (32, 14), (33, 14), (34, 14), (35, 14), (36, 14), (37, 14), (38, 14), (39, 14), (40, 14), (41, 14), (42, 14), (43, 14), (44, 14), (45, 14), 
(45, 15), (45, 16), (45, 17), (45, 18), (45, 19), (45, 20), (45, 21), (46, 21), (47, 21), (48, 21), (49, 21), (50, 21), (51, 21), (52, 21), (53, 21), (54, 21), (54, 22), 
(54, 23), (54, 24), (54, 25), (55, 25), (56, 25), (57, 25), (58, 25), (59, 25), (60, 25), (61, 25), (62, 25), (63, 25), (64, 25), (65, 25), (66, 25), (67, 25), (68, 25), 
(69, 25), (70, 25), (71, 25), (72, 25), (73, 25), (74, 25), (75, 25), (76, 25), (77, 25), (78, 25), (79, 25), (79, 24), (79, 23), (79, 22), (79, 21), (79, 20), (79, 19), 
(79, 18), (79, 17), (79, 16), (79, 15), (79, 14), (79, 13), (78, 13), (77, 13), (76, 13), (75, 13), (74, 13), (73, 13), (72, 13), (71, 13), (70, 13), (69, 13), (68, 13), (68, 12), 
(68, 11), (68, 10), (69, 10), (70, 10), (71, 10), (72, 10), (73, 10),(74, 10), (75, 10), (76, 10), (77, 10), (78, 10), (79, 10), (80, 10), (81, 10), (82, 10), (82, 9), (82, 8), (82, 7), 
(82, 6), (83, 6), (84, 6), (85, 6), (86, 6), (87, 6), (88, 6), (89, 6), (90, 6), (91, 6), (92, 6), (93, 6), (94, 6), (95, 6)]

Tuen_Ma_2_train = Tuen_Ma_train[::-1]

South_Island_train = [(56, 29), (57, 29), (58, 29), (59, 29), (60, 29), (61, 29), (61, 30), (61, 31), (61, 32), (61, 33), (61, 34), (60, 34), (59, 34), (58, 34), (57, 34), (56, 34), (55, 34), (54, 34), 
(53, 34), (53, 35), (52, 35), (51, 35), (50, 35), (49, 35), (48, 35), (47, 35), (46, 35), (45, 35), (44, 35), (45, 35), (46, 35), (47, 35), (48, 35), (49, 35), (50, 35), 
(51, 35), (52, 35), (53, 35), (53, 34), (54, 34), (55, 34), (56, 34), (57, 34), (57, 33), (56, 33), (55, 33), (54, 33), (53, 33), (52, 33), (51, 33), (50, 33), (49, 33), 
(48, 33), (47, 33), (46, 33), (45, 33), (44, 33), (43, 33), (42, 33), (41, 33), (41, 32), (41, 31), (41, 30), (41, 29), (42, 29), (43, 29), (44, 29)]

Northern_Link_train = [(24, 8), (25, 8), (26, 8), (27, 8), (28, 8), (29, 8), (30, 8), (31, 8), (32, 8), (33, 8), (34, 8), (35, 8), (36, 8), (37, 8), (38, 8), (39, 8), (40, 8), (41, 8), 
(42, 8), (43, 8), (44, 8), (45, 8), (46, 8), (47, 8), (48, 8), (49, 8), (50, 8), (50, 7), (50, 6), (50, 5), (50, 4)]

Squares = [(40, 28), (44, 28), (48, 28), (52, 28), (56, 28), (60, 28), (64, 28), (68, 28), (72, 28), (76, 28), (80, 28), (84, 28), (88, 28), (92,28), (96, 28), (100, 28), 
(103, 28), (63, 15), (67, 15), (71, 15), (75, 15), (79, 15), (83, 15), (60, 17), (60, 19), (60, 21), (85, 16), (85, 18), (85, 20), (85, 22), (88, 23), (92, 23), (25, 15), 
(29, 15), (33, 15), (37, 15), (41, 15), (45, 15), (49, 15), (53, 15), (57, 15), (59, 17), (59, 19), (59, 21), (59, 23), (59, 25), (52, 27), (56, 27), (80, 27), (84, 27),
(104, 22), (107, 22), (88, 24), (92, 24), (100, 24), (103, 25), (41, 16), (52, 26), (48, 26), (44, 18), (44, 23), (34, 20), (34, 25), (25, 26), (45, 18), (45, 15), (51, 21), 
(59, 25), (67, 25), (79, 15), (73, 25), (79, 18), (79, 20), (79, 22), (25, 14), (24, 8), (13, 5), (17, 5), (21, 5), (11, 14), (68, 12), (11, 8), (73, 13), (70, 10), (74, 10), 
(78, 10), (82, 8), (84,6), (88, 6), (92, 6), (95, 6), (60, 27), (67, 25), (67, 15), (67, 6), (67, 8), (67, 10), (67, 12), (67, 21), (55, 4), (58, 4), (61, 4), (64, 4), 
(55, 2), (46, 2), (50, 4), (56, 29), (61, 32), (57, 34), (44, 35), (49, 35), (44, 29), (41, 30), (41, 32), (45, 33), (49, 33), (53, 33), (57, 33), (36, 8), (48, 8), (50, 6)]

#################################################################################   END OF DATA   ################################################################################################

###############################################################################################################

#USER INTRFACE
def Main_menu(stdscr):
    #curser is set to invisible
    curses.curs_set(0)

    #To draw the pointing arrow in the main menu
    def draw_pointer(pointer_pos):
        stdscr.addstr((y_start + y_end)//2 + (pointer_pos - 4), (x_start + x_end)//2 - len(Introduction[pointer_pos])//2 - 1, pointer[0])
        stdscr.addstr((y_start + y_end)//2 + (pointer_pos - 4), (x_start + x_end)//2 + len(Introduction[pointer_pos])//2 +1, pointer[1])
        return
        
    stdscr.erase()

    #To get the dimension of the screen 
    height, width = stdscr.getmaxyx()




    curses.halfdelay(5) 

    message = "Welcome To The Game! You Are Playing Subway Survive Right Now!"
    message_len = len(message)
    
    #The dimensions of the frame of the main menu
    y_start = height//2 - 10
    y_end = y_start + 20    
    x_start = width//2 - 50 
    x_end = x_start + 100   

    #What is going to print on the main menu page
    Introduction = ['Welcome To The Game!', 
               '---SUBWAY SURVIVE---', 
               " Start ", 
               " How To Play ",
               "   Quit  "]

    #This shows the starting value of the top welcoming message
    x_top = x_end - message_len - 1
    y_top = y_start + 1  

    #This shows the starting value of the bottom welcoming message
    x_bottom = x_end - message_len - 1 
    y_bottom = y_end - 1  

    #The pointer arrow and pointer_pos shows where the pointer is at with respect to the Introduction list
    pointer = [">", "<"]
    pointer_pos = 2

    while True:
        stdscr.erase()

        #Draws the frame
        frame(y_start, y_end, x_start, x_end)

        #Adds the Introduction text into the middle of the frame
        for i in range(0, 2):
            stdscr.addstr((y_start + y_end)//2 + (i-4), (x_start + x_end)//2 - len(Introduction[i])//2, Introduction[i], Cyan)
        for i in range(2, 5):
            stdscr.addstr((y_start + y_end)//2 + (i-4), (x_start + x_end)//2 - len(Introduction[i])//2, Introduction[i], Red)

        #Adds the pointer to the corresponding position in Introduction list marked by pointer_pos
        draw_pointer(pointer_pos)

        #The welcoming message moves with time
        x_top -= 1

        #If the welcoming message moves to the edge of the frame, restart its movement from the other side of the frame
        if x_top < x_start + 1:  
            x_top = x_end - message_len - 1 

        #This is the same for the bottom welcoming message
        x_bottom -= 1  
        if x_bottom < x_start + 1:  
            x_bottom = x_end - message_len - 1  

        stdscr.addstr(y_top, x_top, message)
        stdscr.addstr(y_bottom, x_bottom, message)


        stdscr.refresh()  
        try:
            key = stdscr.getch()
        except:
            key = None

        #This validates if the input from user is the key "Enter" or not. If yes and the pointer is at the "Start" position, return this function and start the main game function.
        #If How_To_Play is entered, call the How_To_Play function to show that page. Once the user returns the "How_To_Play" page, continue the loop and reset the pointer at "Start".
        #If "Quit" is entered, exit() the code.
        if key in (curses.KEY_ENTER, 10, 13):
            if pointer_pos == 2:
                return 
            elif pointer_pos == 3:
                How_To_Play(stdscr)
                pointer_pos = 2
                continue
            elif pointer_pos == 4:
                exit()
        
        #This ensures that the pointer can't move above start and below quit.
        if (pointer_pos + 1 > 4 and key == curses.KEY_DOWN) or (pointer_pos - 1 < 2 and key == curses.KEY_UP):
            continue

        #moves the pointer position to the desired direction
        pointer_pos = (
            pointer_pos - 1 if key == curses.KEY_UP 
            else pointer_pos + 1 if key == curses.KEY_DOWN 
            else pointer_pos
        )



def How_To_Play(stdscr):
    stdscr.erase()

    #To draw the pointing arrow in the main menu
    def draw_pointer(pointer_pos):
        stdscr.addstr((y_start + y_end)//2 + 2 * (pointer_pos - 2), (x_start + x_end)//2 - len(script[pointer_pos])//2 - 1, pointer[0])
        stdscr.addstr((y_start + y_end)//2 + 2 * (pointer_pos - 2), (x_start + x_end)//2 + len(script[pointer_pos])//2 +1, pointer[1])
        return

    #The dimensions of the frame
    y_start = 2
    y_end = 12
    x_start = 110
    x_end = 150

    #What is going to print at the page
    script = [' About The Game ',
              ' Rules ',
              ' Game Controls ',
              ' FAQ ',
              '  Return ']

    #The pointer arrow and the position of the pointer with respect the script list
    pointer = [">", "<"]
    pointer_pos = 0

    while True:
        stdscr.erase()

        #This is drawing MTR lines.
        game_setup(*[[] for i in range(12)])

        stdscr.addstr(28, 44, '👨')

        #Draws the frame
        frame(y_start, y_end, x_start, x_end)


        #Draws the script list at the middle of the frame
        for index, item in enumerate(script):
            stdscr.addstr((y_end + y_start)//2 + 2 * (index - 2), (x_end + x_start)//2 - len(item)//2, item)

        #Draws the pointer at the position of the pointer with respect to the script list
        draw_pointer(pointer_pos)

        stdscr.refresh()
        try:
            key = stdscr.getch()
        except:
            key = None

        #Checks if user pressed "Enter" key. If yes and pointer is at any one, call that function and go that page. When returned, continue the loop.
        if key in (curses.KEY_ENTER, 10, 13):
            if pointer_pos == 0:
                About_The_Game(stdscr)
                continue
            if pointer_pos == 1:
                Rules(stdscr)
                continue
            elif pointer_pos == 2:
                Game_Controls(stdscr)
                continue
            elif pointer_pos == 3:
                FAQ(stdscr)
                continue
            elif pointer_pos == 4:
                return

        #make sure the pointer won't be above About_The_Game and below Return
        if (pointer_pos + 1 > 4 and key == curses.KEY_DOWN) or (pointer_pos - 1 < 0 and key == curses.KEY_UP):
            continue

        #Moves the pointer
        pointer_pos = (
            pointer_pos - 1 if key == curses.KEY_UP 
            else pointer_pos + 1 if key == curses.KEY_DOWN 
            else pointer_pos
        )


def About_The_Game(stdscr):
    stdscr.erase()

    #The dimensions of the frame
    y_start = 2
    y_end = 12
    x_start = 110
    x_end = 150

    #What is going to be said on the page.
    script = ['Inspired by the classic Pacman game', 
                'Subway_Survive is a puzzle game where',
                'players have to navigate their way',
                'around Hong Kong MTR map with the goal',
                'of reaching all MTR stations while',
                'avoid getting hit by the trains that',
                'are coming after the players.']

    while True:
        stdscr.erase()

        #This is drawing MTR lines.
        game_setup(*[[] for i in range(12)])

        stdscr.addstr(28, 44, '👨')

        #Draws the frame
        frame(y_start, y_end, x_start, x_end)

        #Draws the script list one by one
        for i, item in enumerate(script):
            stdscr.addstr((y_start + y_end)//2 - 4 + i, (x_start + x_end)//2 - 19, item)

        #Draws the "Return" button
        stdscr.addstr((y_start + y_end)//2 - 3 + len(script), (x_start + x_end)//2 - len(' Return ')//2, '> ' + 'Return' + ' <')

        stdscr.refresh()

        try:
            key = stdscr.getch()
        except:
            key = None

        if key in (curses.KEY_ENTER, 10, 13):
            return


def Rules(stdscr):
    stdscr.erase()

    #Dimensions of the frame
    y_start = 2
    y_end = 24
    x_start = 108
    x_end = 157

    #The Objective part that is going to be shown on the screen
    Objective_script = ['Objective:',
                        '1. Reach all stations',
                        '2. Escape from the coming trains']

    #The Rules part that is going to be shown on the screen
    Rules_script = ['Rules:',
                    '1. Player can only walk along the lines',
                    '2. Player can only change lines at some points:',
                    '3. Player will start at HKU station',
                    '4. Player will be represented as "👨"',
                    '5. Trains will be represented as "🚃"',
                    '6. There will be up to two trains per line',
                    '7. Go to the ports with A/B/S to take transport',
                    '8. Transportation lines are safe']

    while True:
        stdscr.erase()


        #This is drawing MTR lines.
        game_setup(*[[] for i in range(12)])

        stdscr.addstr(28, 44, '👨')

        frame(y_start, y_end, x_start, x_end)

        #Draws the Objective script list one by one
        for i, item in enumerate(Objective_script):
            stdscr.addstr(3 + i, (x_start + x_end)//2 - 22, item)

        #Draws the Rules script list with examples listed between the third and fourth item of the list
        for i, item in enumerate(Rules_script[:3]):
            stdscr.addstr(7 + i, (x_start + x_end)//2 - 22, item)
        drawing_vertically_without_appending(11,13,116,Red)
        drawing_vertically_without_appending(11,13,117,Green)
        stdscr.addstr(12,116,'▢▢')
        stdscr.addstr(11,130,'▢')
        stdscr.addstr(12,130,'▢')
        drawing_horizontally_without_appending(131,133,11,Red)
        drawing_horizontally_without_appending(131,133,12,Green)
        drawing_horizontally_without_appending(142,146,11,Red)
        drawing_vertically_without_appending(10,12,144,Green)
        stdscr.addstr(11,144,'▢')

        for i, item  in enumerate(Rules_script[3:]):
            stdscr.addstr(14 + i, 110, item)

        #Draws the return button
        stdscr.addstr(y_end - 1, (x_start + x_end)//2 - len(' Return ')//2, '> ' + 'Return' + ' <')

        stdscr.refresh()

        try:
            key = stdscr.getch()
        except:
            key = None

        if key in (curses.KEY_ENTER, 10, 13):
            return

def Game_Controls(stdscr):
    stdscr.erase()

    #Dimensions of the frame
    y_start = 2
    y_end = 24
    x_start = 108
    x_end = 157

    #What is going to be shown on the screen
    script = ['Game Controls:',
              '',
              'Arrow keys:',
              'For up/down/left/right movements',
              'Each click represent one tile of movement',
              'Press arrow key multiple times to move',
              '',
              'Backspace key:',
              'Bus/Airplane/Ship marked on the map by B/A/S',
              'Arrive B/A/S, and then press backspace',
              'Press backspace key to exit when arrived',
              'Note: no trains when player is on the vehicle',
              '',
              'At Disneyland Station, press the backspace',
              'key to see magic!',
              "-- which is, to teleport to a random station",
              "",
              'Q: To exit the game']

    while True:
        stdscr.erase()

        #This is drawing MTR lines.
        game_setup(*[[] for i in range(12)])

        stdscr.addstr(28, 44, '👨')

        #Draws the frame
        frame(y_start, y_end, x_start, x_end)

        #Draws the script list inside the frame one by one
        for i, item in enumerate(script):
            stdscr.addstr(3 + i, (x_start + x_end)//2 - 22, item)

        #Draws the return button
        stdscr.addstr(y_end - 1, (x_start + x_end)//2 - len(' Return ')//2, '> ' + 'Return' + ' <')

        stdscr.refresh()

        try:
            key = stdscr.getch()
        except:
            key = None

        if key in (curses.KEY_ENTER, 10, 13):
            return



def FAQ(stdscr):
    stdscr.erase()

    #Dimensions of the frame
    y_start = 2
    y_end = 31
    x_start = 107
    x_end = 158

    #The first question and answer that is going to be shown inside the frame on the screen
    Q1 = ["Q: I can't move upwards/downwards even if the",
          "position I want to move to isn't out of",
          "bounds. Is it a bug?",
          "",
          "A: Try to move to the right/left for one more",
          "tile and then move upwards. The player 👨" ,
          "and train 🚃 emoji take two characters" ,
          "instead of one so that it may cause some trouble."]

    #The second question and answer that is going to be shown inside the frame on the screen
    Q2 = ["",
          "",
          "Q: Why the empty square does not turn black when",
          "I passed the station?",
          "",
          "A: Again, try to move to the right/left for one",
          "more tile and it should become a black square."]

    #The third question and answer that is going to be shown inside the frame on the screen
    Q3 = ["",
          "",
          "Q: Is it my illusion or is the train moving",
          "faster when I am moving?",
          "",
          "A: Yes, the train may be travelling in a higher",
          "speed when player moves, especially if the player",
          "holds the arrow key. This is a game mechanic to",
          "prevent the player from outspeeding the trains to",
          "retain the involvement of the player. and to",
          "increase fairness"]

    while True:
        stdscr.erase()

        #This is drawing MTR lines.
        game_setup(*[[] for i in range(12)])

        stdscr.addstr(28, 44, '👨')

        #Draws the frame
        frame(y_start, y_end, x_start, x_end)

        #Draws the first question and answer inside the frame
        for i, item in enumerate(Q1):
            stdscr.addstr(3 + i, (x_start + x_end)//2 - 23, item)

        #Draws the second question and answer inside the frame
        for i, item in enumerate(Q2):
            stdscr.addstr(3 + len(Q1) + i, (x_start + x_end)//2 - 23, item)

        #Draws the third question and answer inside the frame
        for i, item in enumerate(Q3):
            stdscr.addstr(3 + len(Q1) + len(Q2) + i, (x_start + x_end)//2 - 23, item)

        #Draws the return button
        stdscr.addstr(y_end - 1, (x_start + x_end)//2 - len(' Return ')//2, '> ' + 'Return' + ' <')

        stdscr.refresh()

        try:
            key = stdscr.getch()
        except:
            key = None

        if key in (curses.KEY_ENTER, 10, 13):
            return


#####################################################


#MAIN GAME LOOP


def main(stdscr):
   
    #set the cursor's visibility to invisible
    curses.curs_set(0)


   
    
    x_coor,y_coor = 44,28
    Plane_color=Gray
    Ship_color=Gray
    Bus_color=Gray
    plane_count_1=True
    plane_count_2=False 
    plane_count_3=False
    ship_count_1=True
    ship_count_2=False
    bus_count_1= True
    bus_count_2= False
    x_coor_plane,y_coor_plane=23,26
    x_coor_ship,y_coor_ship=106,28
    x_coor_bus, y_coor_bus =98,6


    #clears the screen
    stdscr.clear()
    Lifecount = 5
    man = '👨'
    state = 'men'

    Island_count = Kwun_Tong_count = Tusen_Wan_count = Tseung_Kwan_O_count = Tung_Chung_count = East_Rail_count = Tuen_Ma_count = Tuen_Ma_2_count = South_Island_count = North_Island_count = Northern_Link_count = 0
   
   ################################################################################   DATA   #######################################################################################

    Black_Square = {(44, 28)}
   
    death_coor = [(0, 0)]

#################################################################################   END_OF_DATA   ######################################################################################

    while True:
        curses.halfdelay(5)

        stdscr.erase()

        #enables an attribute until it's switched off and the codes between will automatically be enabled with the attribute so that it is more convenient.
        #In this case, I enabled the black color and the code below will have the color black with white be the background color.
        stdscr.attron(Red)

        #stdscr.border function gives a border around the screen with default characters being - and |. In following code, the border will be 
        #comprised of *.
        stdscr.border('*', '*', '*', '*', '*', '*', '*', '*')

        #disables the black color attribute
        stdscr.attroff(Red)
        


        #this function draws straight lines horizontally, while appending the coordinate of the lines to different MTR lines, which is a list.

        #players need to be moving along the lines. This function will be checking if the player is moving in the line by seeing whether the player's next coordinates are in the MTR lines. 
        #If not it will return True which will forbid the player from moving out of bounds.
        def out_of_bounds(x, y, line):
            if (x, y) not in line:
                return True
            return False
            
        #This function will add the turning points such as '╭' or '╰' of lines into the list of different MTR lines


        #There is one train for each MTR lines, except for Tuen Ma line, Disneyland Resort line and Northern Link line, which has 2 and no trains respectively. For each train, a sorted list with the coordinates 
        #of the whole line is given. The count in the function indicates the position of the train and the function will return the train's x and y coordinates. This function increases the 
        #readability of the code.
        def train_moving(count,line):
            return line[count][1],line[count][0]

        #This function monitors the situation of each train. If the train hasn't reached the end of the list, i.e. the end of the MTR line, count will increase by 1. Otherwise, the list will 
        #be reversed and count will change to 0, meaning the train will move in opposite direction.
        def check_train(count, line):
            if count+1 < len(line):
                count += 1
                return count
            else:
                line.reverse()
                count = 0
                return count

        #Prints the ending message either if the player wins or loses
        def animation(win: bool):
            You_Win = [r'  ____ ____  _____ _____ ____         ____ _   _ _            ______________ ___________   ',
                       r' / ___|  _ \| |\  |  ___|  _ \    /\ |_ __| | | | |       /\ |_ __|_ _|  _ \|  \  |  ___|  ',
                       r'| |     | | | | \ | | __  | | |  /_ \   | | | | | |      /_ \ | |  | |  | | | | \ |\___ \  ',
                       r'| |___  | | | |\  | |___| __ <  /___ \  | | |_| | |___  /___ \| |  | |  | | | |\  | ___  | ',
                       r' \____|\___/|_|_\_|\____|_| \_\/_    _\_|  \___/ _____|/_    _\_|  ___|\___/ _| \_|_____/  '
                        ]
            You_Lose = [r'__    _____  _   _   _     ___  ____  _____ ',
                        r'\ \  / / _ \| | | | | |   / _ \/ ___|| ____|',
                        r' \ \/ / | | | | | | | |  | | | \___ \|  _|  ',
                        r'  |  || |_| | |_| | | |__| |_| |___) | |___ ',
                        r'  |__| \___/ \___/  |_____\___/|____/|_____|'
                        ]
            title = You_Win if win else You_Lose
            #Ensures the message is printed at the middle of the screen
            x_pos, y_pos = (curses.COLS - len(title[0]))//2, curses.LINES//2 - 2
            for i in range(1, 5):
                title[i] = ' ' * x_pos + title[i]
            return y_pos, x_pos, '\n'.join(title)

#The following lines of code separated are all datas and are not game logic. 
########################################################################   DATA   #####################################################################################################
        #Each MTR line is given an empty list for storage of data. 
        Island_Line = []
        Kwun_Tong_Line = []
        Tusen_Wan_Line = []
        Tseung_Kwan_O_Line = []
        Tung_Chung_Line = [] 
        East_Rail_Line = [] 
        Tuen_Ma_Line = []
        South_Island_Line = []
        North_Island_Line = []
        Northern_Link_Line = []
        Disneyland_Resort_Line = []
        Airplane_Ship_Bus = []

        #This list will later be stored with the coordinates of all MTR lines.
        line_coor = []

        #This list will later be stored with the coordinates of all current train coordinates.
        train = []


        #They are drawing each MTR lines while appending the coordinates of them into different list of MTR lines for later usage.
        game_setup(Island_Line, Kwun_Tong_Line, Tusen_Wan_Line, Tseung_Kwan_O_Line, 
            Tung_Chung_Line, Tuen_Ma_Line, Disneyland_Resort_Line, East_Rail_Line, South_Island_Line, North_Island_Line, Northern_Link_Line, Airplane_Ship_Bus)



        #These lines of code are drawing the travel routes for transportation, i.e. Airplane/Ship/Bus.




        #These lines of code create the help guide of MTR lines corresponding to their colours
        drawing_horizontally_without_appending(114,144,37,Gray)
        stdscr.addstr(37,145,'╯',Gray)
        stdscr.addstr(37,113,'╰',Gray)
        drawing_vertically_without_appending(23,36,113,Gray)
        drawing_vertically_without_appending(23,36,145,Gray)
        stdscr.addstr(22,113,'╭',Gray)
        stdscr.addstr(22,145,'╮',Gray)
        drawing_horizontally_without_appending(114,144,22,Gray)
        stdscr.addstr(23,114,'MTR lines')
        stdscr.addstr(24,114,'Island Line - ')
        stdscr.addstr(25,114,'Kwun Tong Line -')
        stdscr.addstr(26,114,'Tsuen Wan Line - ')
        stdscr.addstr(27,114,'Tseung Kwan O Line - ')
        stdscr.addstr(28,114,'Tung Chung Line  - ')
        stdscr.addstr(29,114,'East Rail Line - ')
        stdscr.addstr(30,114,'Tuen Ma Line - ')
        stdscr.addstr(31,114,'South Island Line - ')
        stdscr.addstr(32,114,'North Island Line - ')
        stdscr.addstr(33,114,'Northern Link Line - ')
        stdscr.addstr(34,114,'Disneyland Resort Line - ')
        stdscr.addstr(35,114,'Airplane/Ship/Bus - ')
        stdscr.addstr(36,114,'Airplane: A  Ship: S  Bus: B ')
        stdscr.addstr(30,75,'Interchange Station:')
        drawing_vertically_without_appending(32,34,75,Red)
        drawing_vertically_without_appending(32,34,76,Green)
        stdscr.addstr(33,75,'▢▢')
        stdscr.addstr(33,80,'▢')
        stdscr.addstr(34,80,'▢')
        drawing_horizontally_without_appending(81,83,33,Red)
        drawing_horizontally_without_appending(81,83,34,Green)
        drawing_horizontally_without_appending(86,90,33,Red)
        drawing_vertically_without_appending(32,34,88,Green)
        stdscr.addstr(33,88,'▢')
        for y in range (2):
            for x in range(12):
                stdscr.addstr(x+24,140+y*4,'▢')

        for i, j in enumerate([Blue, Green, Red, Purple, Orange, lightblue, DarkYellow, lightgreen, Beige, Magenta, Pink, Gray]):
                drawing_horizontally_without_appending(141,143,24+i,j)

        stdscr.addstr(*death_coor[0], 'x', Red)
        
        for x, y in Black_Square:
            stdscr.addstr(y, x, '▮')

        stdscr.addstr(y_coor,x_coor,man)
        stdscr.addstr(y_coor_plane,x_coor_plane,'A',Plane_color)
        stdscr.addstr(y_coor_ship,x_coor_ship,'S',Ship_color)
        stdscr.addstr(y_coor_bus,x_coor_bus,'B',Bus_color)
        stdscr.addstr(1,50,'ESCAPE FROM THE COMING TRAIN!',Red)
        stdscr.addstr(2,110,'👨X'+str(Lifecount),Gray)
        stdscr.addstr(3,110,f"State: {state}",Gray)
        stdscr.addstr(4,110,f"Score: {len(list(set(Black_Square)))}")
        stdscr.addstr(5,110,'Game Controls:',Gray)
        stdscr.addstr(6,110,'Arrow keys:', Gray)
        stdscr.addstr(7,110,'For up/down/left/right movements',Gray)
        stdscr.addstr(8,110,'Each click represent one tile of movement',Gray)
        stdscr.addstr(9,110,'Press arrow key multiple times to move',Gray)
        stdscr.addstr(11,110,'Backspace key:',Gray)
        stdscr.addstr(12,110,'Bus/Airplane/Ship marked on the map by B/A/S',Gray)
        stdscr.addstr(13,110,'Arrive B/A/S, and then press backspace',Gray)
        stdscr.addstr(14,110,'Press backspace key to exit when arrived',Gray)
        stdscr.addstr(15,110,'Note: no trains when player is on the vehicle',Gray)
        stdscr.addstr(17,110,'At Disneyland Station, press the backspace',Gray)
        stdscr.addstr(18,110,'key to see magic!',Gray)
        stdscr.addstr(19,110,"-- which is, to teleport to a random station",Gray)
        stdscr.addstr(*train_moving(Island_count, Island_train), '🚃')
        stdscr.addstr(*train_moving(Kwun_Tong_count, Kwun_Tong_train), '🚃')
        stdscr.addstr(*train_moving(Tusen_Wan_count, Tusen_Wan_train), '🚃')
        stdscr.addstr(*train_moving(Tseung_Kwan_O_count, Tseung_Kwan_O_train), '🚃')
        stdscr.addstr(*train_moving(Tung_Chung_count, Tung_Chung_train), '🚃')
        stdscr.addstr(*train_moving(East_Rail_count, East_Rail_train), '🚃')
        stdscr.addstr(*train_moving(Tuen_Ma_count, Tuen_Ma_train), '🚃')
        stdscr.addstr(*train_moving(South_Island_count, South_Island_train), '🚃')
        stdscr.addstr(*train_moving(Tuen_Ma_2_count, Tuen_Ma_2_train), '🚃')
#####################################################################   END_OF_DATA   ################################################################################################

        #This appends all the current coordinates of trains inside the variable train. The function train_Moving returns the x and y coordinates of the train
        for i in [train_moving(Island_count, Island_train), train_moving(Kwun_Tong_count, Kwun_Tong_train), train_moving(Tusen_Wan_count, Tusen_Wan_train), 
        train_moving(Tseung_Kwan_O_count, Tseung_Kwan_O_train), train_moving(Tung_Chung_count, Tung_Chung_train), train_moving(East_Rail_count, East_Rail_train), 
        train_moving(Tuen_Ma_count, Tuen_Ma_train), train_moving(South_Island_count, South_Island_train), train_moving(Tuen_Ma_2_count, Tuen_Ma_2_train)]:
            train.append(i)

        #This check if the train has reached the end of that line. If yes, the list of the line of the train will be reversed and the train will be moving in the opposite direction
        Island_count = check_train(Island_count, Island_train)
        Kwun_Tong_count = check_train(Kwun_Tong_count, Kwun_Tong_train)
        Tusen_Wan_count = check_train(Tusen_Wan_count, Tusen_Wan_train)
        Tseung_Kwan_O_count = check_train(Tseung_Kwan_O_count, Tseung_Kwan_O_train)
        Tung_Chung_count = check_train(Tung_Chung_count, Tung_Chung_train)
        East_Rail_count = check_train(East_Rail_count, East_Rail_train)
        Tuen_Ma_count = check_train(Tuen_Ma_count, Tuen_Ma_train)
        Tuen_Ma_2_count = check_train(Tuen_Ma_2_count, Tuen_Ma_2_train)
        South_Island_count = check_train(South_Island_count, South_Island_train)  

        #Stores all coordinates of the lines in one big variable named line_coor for easy access
        for i in [Squares, Island_Line, Kwun_Tong_Line, Tusen_Wan_Line, Tseung_Kwan_O_Line, Tung_Chung_Line, East_Rail_Line, Tuen_Ma_Line, South_Island_Line, North_Island_Line, 
        Northern_Link_Line, Disneyland_Resort_Line, Airplane_Ship_Bus]:
            line_coor.extend(i)
        try:
            key = stdscr.getkey()
        except:
            key = None

        #If the key 'q' is pressed, quit the game.
        if key == 'q':
            return

        #Checks if the user is at interchanging station or not. If not, this doesn't allow the user to change to other lines.
        if (53 <= x_coor <= 55 and y_coor == 34) or (26 <= x_coor <= 44 and y_coor == 15) or (33 <= x_coor <= 39 and y_coor == 16) or (42 <= x_coor <= 44 and y_coor == 16) or ((41 <= x_coor <= 42 or 57 <= x_coor <= 61) and y_coor == 29) or ((53 <= x_coor <= 54 or 57 <= x_coor <= 59 or 61 <= x_coor <= 67 or 81 <= x_coor <= 82 or x_coor == 85) and y_coor == 28) or ((85 <= x_coor <= 86 or 89 <= x_coor <= 90) and y_coor == 24):
            if key == 'KEY_UP':
                continue
        if (53 <= x_coor <= 55 and y_coor == 33) or (26 <= x_coor <= 44 and y_coor == 14) or (33 <= x_coor <= 39 and y_coor == 15) or (42 <= x_coor <= 44 and y_coor == 15) or ((41 <= x_coor <= 42 or 57 <= x_coor <= 61) and y_coor == 28) or ((53 <= x_coor <= 54 or 57 <= x_coor <= 59 or 61 <= x_coor <= 67 or 81 <= x_coor <= 82 or x_coor == 85) and y_coor == 27) or ((85 <= x_coor <= 86 or 89 <= x_coor <= 90) and y_coor == 23):
            if key == 'KEY_DOWN':
                continue
        if (x_coor == 60 and y_coor == 27) or (x_coor == 60 and (15 <= y_coor <= 16 or y_coor == 18 or y_coor == 20)) or (x_coor == 45 and (16 <= y_coor <= 17 or 19 <= y_coor <= 21)) or (x_coor == 68 and (10 <= y_coor <= 11 or y_coor == 13)):
            if key == 'KEY_LEFT':
                continue
        if (x_coor == 59 and (15 <= y_coor <= 16 or y_coor == 18 or y_coor == 20)) or (x_coor == 59 and y_coor == 27) or (x_coor == 44 and (16 <= y_coor <= 17 or 19 <= y_coor <= 21)) or (x_coor == 67 and (10 <= y_coor <= 11 or y_coor == 13)):
            if key == 'KEY_RIGHT':
                continue


        #the player can only move along the MTR lines. The out_of_bounds function validates whether the player moves out of bounds by checking if the player’s 
        #coordinate is in the list of line_coor. If yes, the function will return True, otherwise return False.If the out of bounds function returns False, 
        #this function will then allow the player to move to the desired direction by 1 unit and returns the new coordinates. Otherwise, the player’s coordinate won’t be changed. 
        #after the player has moved, it will determine if the player has collided with the train by checking whether the coordinate of the player match a set of coordinates
        #in train, which is a list that stores tuples of current coordinates of every moving train. If yes, player’s life will be deducted by 1. This function also checks if 
        #the player has reached a station or not. The variable Squares stores the coordinates of all stations inside a list and if the player’s coordinate collide with a set 
        #of coordinates from Squares, the set of coordinate will be stored in variable Black_Square. 
        def move(statex, statey, Lifecount):
            new_statex, new_statey = statex, statey
            if key == 'KEY_UP' :
                if not out_of_bounds(statex, statey - 1, line_coor):
                    new_statey -= 1
            elif key == 'KEY_DOWN':
                if not out_of_bounds(statex, statey + 1, line_coor):
                    new_statey += 1
            elif key == 'KEY_LEFT':
                if not out_of_bounds(statex - 1, statey, line_coor):
                    new_statex -= 1
            elif key == 'KEY_RIGHT':
                if not out_of_bounds(statex + 1, statey, line_coor):
                    new_statex += 1
            if ((statey, statex) in train) or ((new_statey, new_statex) in train):
                Lifecount -= 1
                death_coor[0] = (statey, statex)

            if (statex, statey) in Squares:
                Black_Square.add((statex, statey))
                
            return new_statex , new_statey, Lifecount
        
        #The function shifts control from man to public transport.
        def from_men_to_public(statex, statey, state,
        plane_count_1, plane_count_2, plane_count_3,
        ship_count_1, ship_count_2,
        bus_count_1, bus_count_2,
        man, Plane_color, Ship_color, Bus_color):
            new_statex, new_statey = statex, statey
            new_state = state
            new_plane_count_1 = plane_count_1
            new_plane_count_2 = plane_count_2
            new_plane_count_3 = plane_count_3
            new_ship_count_1 = ship_count_1
            new_ship_count_2 = ship_count_2
            new_bus_count_1 = bus_count_1
            new_bus_count_2 = bus_count_2
            new_man = man
            new_Plane_color = Plane_color
            new_Ship_color = Ship_color
            new_Bus_color = Bus_color

            # Handle state changes based on coordinates and key presses
            #when the state is public transport, it will turn to red.
            #There are 7 place to park the transport .
            #If the transport parks at the barriers, the transport_count_x will be True
            #The men logo will disappear , it will trun to empty 
            if state == 'men':
                if (statex, statey) == (25, 26) and key == 'KEY_BACKSPACE' and plane_count_1:
                    new_Plane_color = Red
                    new_man = ''
                    new_state = 'plane'
                    new_plane_count_1 = False
                elif (statex, statey) == (11, 14) and key == 'KEY_BACKSPACE' and plane_count_2:
                    new_Plane_color = Red
                    new_man = ''
                    new_state = 'plane'
                    new_plane_count_2 = False
                elif (statex, statey) == (44, 35) and key == 'KEY_BACKSPACE' and plane_count_3:
                    new_Plane_color = Red
                    new_man = ''
                    new_state = 'plane'
                    new_plane_count_3 = False
                elif (statex, statey) == (103, 28) and key == 'KEY_BACKSPACE' and ship_count_1:
                    new_Ship_color = Red
                    new_man = ''
                    new_state = 'ship'
                    new_ship_count_1 = False
                elif (statex, statey) == (103, 25) and key == 'KEY_BACKSPACE' and ship_count_2:
                    new_Ship_color = Red
                    new_man = ''
                    new_state = 'ship'
                    new_ship_count_2 = False
                elif (statex, statey) == (95, 6) and key == 'KEY_BACKSPACE' and bus_count_1:
                    new_Bus_color = Red
                    new_man = ''
                    new_state = 'bus'
                    new_bus_count_1 = False
                elif (statex, statey) == (107, 22) and key == 'KEY_BACKSPACE' and bus_count_2:
                    new_Bus_color = Red
                    new_man = ''
                    new_state = 'bus'
                    new_bus_count_2 = False
                return (new_statex, new_statey, new_state,
                    new_plane_count_1, new_plane_count_2, new_plane_count_3,
                    new_ship_count_1, new_ship_count_2,
                    new_bus_count_1, new_bus_count_2,
                    new_man, new_Plane_color, new_Ship_color, new_Bus_color)



        
        #The function shifts control from public transport to man.
        def from_public_to_men(statex, statey, state,
        plane_count_1, plane_count_2, plane_count_3,
        ship_count_1, ship_count_2,
        bus_count_1, bus_count_2,
        man, Plane_color, Ship_color, Bus_color,x_coor,y_coor):
            new_statex, new_statey = statex, statey
            new_state = state
            new_plane_count_1 = plane_count_1
            new_plane_count_2 = plane_count_2
            new_plane_count_3 = plane_count_3
            new_ship_count_1 = ship_count_1
            new_ship_count_2 = ship_count_2
            new_bus_count_1 = bus_count_1
            new_bus_count_2 = bus_count_2
            new_man = man
            new_Plane_color = Plane_color
            new_Ship_color = Ship_color
            new_Bus_color = Bus_color
            if state == 'plane':
                if (statex, statey) == (23, 26) and key == 'KEY_BACKSPACE':
                    new_Plane_color = Gray
                    new_plane_count_1 = True
                    new_man = '👨'
                    new_state = 'men'
                    x_coor,y_coor = 25, 26
                elif (statex, statey) == (11, 16) and key == 'KEY_BACKSPACE':
                    new_Plane_color = Gray
                    new_plane_count_2 = True
                    new_man = '👨'
                    new_state = 'men'
                    x_coor,y_coor = 11, 14
                elif (statex, statey) == (42, 35) and key == 'KEY_BACKSPACE':
                    new_Plane_color = Gray
                    new_plane_count_3 = True
                    new_man = '👨'
                    new_state = 'men'
                    x_coor,y_coor = 44, 35

            # Handle state changes for 'ship'
            elif state == 'ship':
                if (statex, statey) == (106, 28) and key == 'KEY_BACKSPACE':
                    new_Ship_color = Gray
                    new_ship_count_1 = True
                    new_man = '👨'
                    new_state = 'men'
                    x_coor,y_coor = 103, 28
                elif (statex, statey) == (106, 25) and key == 'KEY_BACKSPACE':
                    new_Ship_color = Gray
                    new_ship_count_2 = True
                    new_man = '👨'
                    new_state = 'men'
                    x_coor,y_coor = 103, 25

            # Handle state changes for 'bus'
            elif state == 'bus':
                if (statex, statey) == (98, 6) and key == 'KEY_BACKSPACE':
                    new_Bus_color = Gray
                    new_bus_count_1 = True
                    new_man = '👨'
                    new_state = 'men'
                    x_coor,y_coor = 96, 6
                elif (statex, statey) == (107, 20) and key == 'KEY_BACKSPACE':
                    new_Bus_color = Gray
                    new_bus_count_2 = True
                    new_man = '👨'
                    new_state = 'men'
                    x_coor,y_coor = 107, 22

            return (new_statex, new_statey, new_state,
                    new_plane_count_1, new_plane_count_2, new_plane_count_3,
                    new_ship_count_1, new_ship_count_2,
                    new_bus_count_1, new_bus_count_2,
                    new_man, new_Plane_color, new_Ship_color, new_Bus_color,x_coor,y_coor)

        if state == 'men':
            x_coor, y_coor, Lifecount = move(x_coor,y_coor, Lifecount)
            x_coor, y_coor,state,plane_count_1,plane_count_2,plane_count_3,ship_count_1,ship_count_2,bus_count_1,bus_count_2,man,Plane_color,Ship_color,Bus_color = from_men_to_public(x_coor,y_coor,state,plane_count_1,plane_count_2,plane_count_3,ship_count_1,ship_count_2,bus_count_1,bus_count_2,man,Plane_color,Ship_color,Bus_color)
        elif state == 'plane':
            x_coor_plane, y_coor_plane, Lifecount = move(x_coor_plane,y_coor_plane, Lifecount)
            x_coor_plane, y_coor_plane,state,plane_count_1,plane_count_2,plane_count_3,ship_count_1,ship_count_2,bus_count_1,bus_count_2,man,Plane_color,Ship_color,Bus_color,x_coor,y_coor =from_public_to_men(x_coor_plane,y_coor_plane,state,plane_count_1,plane_count_2,plane_count_3,ship_count_1,ship_count_2,bus_count_1,bus_count_2,man,Plane_color,Ship_color,Bus_color,x_coor,y_coor)
        elif state=='ship':
            x_coor_ship, y_coor_ship, Lifecount = move(x_coor_ship,y_coor_ship, Lifecount)
            x_coor_ship, y_coor_ship,state,plane_count_1,plane_count_2,plane_count_3,ship_count_1,ship_count_2,bus_count_1,bus_count_2,man,Plane_color,Ship_color,Bus_color,x_coor,y_coor =from_public_to_men(x_coor_ship,y_coor_ship,state,plane_count_1,plane_count_2,plane_count_3,ship_count_1,ship_count_2,bus_count_1,bus_count_2,man,Plane_color,Ship_color,Bus_color,x_coor,y_coor)
        elif state =='bus':
            x_coor_bus, y_coor_bus, Lifecount = move(x_coor_bus,y_coor_bus, Lifecount)
            x_coor_bus, y_coor_bus,state,plane_count_1,plane_count_2,plane_count_3,ship_count_1,ship_count_2,bus_count_1,bus_count_2,man,Plane_color,Ship_color,Bus_color,x_coor,y_coor =from_public_to_men(x_coor_bus,y_coor_bus,state,plane_count_1,plane_count_2,plane_count_3,ship_count_1,ship_count_2,bus_count_1,bus_count_2,man,Plane_color,Ship_color,Bus_color,x_coor,y_coor)
       
        if Lifecount == 0:
            stdscr.clear()
            stdscr.addstr(*animation(False), Red)
            stdscr.refresh()
            break
      
        if len(Black_Square) == len(Squares) - 5:
            stdscr.clear()
            stdscr.addstr(*animation('Win'))
            stdscr.refresh()
            break


        #Magic function (teleport to a random station)
        if (x_coor, y_coor) == (40, 25) and key=='KEY_BACKSPACE':
            x_coor,y_coor = random.choice(Squares)

        stdscr.refresh()

    time.sleep(5)    



#This tries to run the code. If it doesn't work, it means that the user's screen is not large enough and needs to be enlarged.
#This runs the Main_menu of the code first. When it is returned, it runs the main game screen of the game. It creates a loop
#such that even if the user quits the game or wins or loses, it returns to the main menu screen and user can play immediately again.
while True:
    try:
        wrapper(Main_menu)
    except curses.error:
        print("Please enlarge window(160*40)")
        break
    try:
        wrapper(main)
    except curses.error:
        print("Please enlarge window(160*40)")
        break

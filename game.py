import curses
import time
import random

LEVEL = [
    "                                                              ",
    "          P                                                   ",
    "        =====                                                 ",
    "        H                                                     ",
    "        H                                                     ",
    "  D     H                                                     ",
    "================         =============                        ",
    "               H         H                                    ",
    "               H         H                                    ",
    "               H         H                                    ",
    "          ==============================                      ",
    "          H                            H                      ",
    "          H                            H                      ",
    "          H                            H                      ",
    "   =======================================                    ",
    "   H                                     H                    ",
    "   H                                     H                    ",
    "   H                                     H                    ",
    "=================================================             ",
]

def draw_level(stdscr, level):
    for y, row in enumerate(level):
        try:
            stdscr.addstr(y + 2, 0, row)
        except curses.error:
            pass

def is_solid(x, y):
    if y < 0 or y >= len(LEVEL):
        return False
    if x < 0 or x >= len(LEVEL[y]):
        return False
    return LEVEL[y][x] == '='

def is_ladder(x, y):
    if y < 0 or y >= len(LEVEL):
        return False
    if x < 0 or x >= len(LEVEL[y]):
        return False
    return LEVEL[y][x] == 'H'

def is_pauline(x, y):
    if y < 0 or y >= len(LEVEL):
        return False
    if x < 0 or x >= len(LEVEL[y]):
        return False
    return LEVEL[y][x] == 'P'

class Barrel:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.direction = 1 # 1 for right, -1 for left
        self.falling = False

    def update(self):
        below_ladder = is_ladder(self.x, self.y + 1)

        if self.falling:
            if not is_solid(self.x, self.y + 1):
                self.y += 1
            else:
                self.falling = False
                self.direction *= -1
        elif below_ladder and random.random() < 0.3:
            self.falling = True
            self.y += 1
        elif not is_solid(self.x, self.y + 1):
            self.falling = True
            self.y += 1
        else:
            if self.direction == 1:
                if self.x < len(LEVEL[0]) - 1 and not is_solid(self.x + 1, self.y):
                    self.x += 1
                else:
                    self.direction = -1
            else:
                if self.x > 0 and not is_solid(self.x - 1, self.y):
                    self.x -= 1
                else:
                    self.direction = 1

def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(1)
    stdscr.timeout(100)

    sh, sw = stdscr.getmaxyx()

    # Game states
    state = "PLAYING"

    # Mario's start position
    start_x = 2
    start_y = 17

    player_x = start_x
    player_y = start_y

    velocity_y = 0
    jumping = False

    barrels = []
    barrel_spawn_timer = 0

    while True:
        stdscr.clear()

        if state == "PLAYING":
            draw_level(stdscr, LEVEL)
            stdscr.addstr(0, 0, "Donkey Kong CLI - Press 'q' to quit")

            key = stdscr.getch()
            if key == ord('q'):
                break

            on_ladder = is_ladder(player_x, player_y)
            below_ladder = is_ladder(player_x, player_y + 1)
            on_ground = is_solid(player_x, player_y + 1) or (below_ladder and not on_ladder and not jumping)

            if key == curses.KEY_LEFT:
                if player_x > 0 and not is_solid(player_x - 1, player_y):
                    player_x -= 1
            elif key == curses.KEY_RIGHT:
                if player_x < len(LEVEL[0]) - 1 and not is_solid(player_x + 1, player_y):
                    player_x += 1
            elif key == curses.KEY_UP:
                if on_ladder or below_ladder:
                    player_y -= 1
            elif key == curses.KEY_DOWN:
                if on_ladder or below_ladder:
                    if not is_solid(player_x, player_y + 1):
                        player_y += 1
            elif key == ord(' ') and on_ground and not on_ladder:
                velocity_y = -2
                jumping = True

            if not on_ladder:
                if velocity_y < 0:
                    player_y += velocity_y
                    velocity_y += 1
                elif not on_ground and velocity_y >= 0:
                    player_y += 1

            if on_ground:
                jumping = False

            # Bounds checking
            if player_x < 0: player_x = 0
            if player_x >= len(LEVEL[0]): player_x = len(LEVEL[0]) - 1
            if player_y < 0: player_y = 0
            if player_y >= len(LEVEL): player_y = len(LEVEL) - 1

            # Keep player above solid ground
            while is_solid(player_x, player_y) and not on_ladder:
                player_y -= 1

            # Check win condition
            if is_pauline(player_x, player_y) or is_pauline(player_x, player_y + 1) or is_pauline(player_x, player_y - 1):
                state = "WIN"

            # Barrel logic
            barrel_spawn_timer += 1
            if barrel_spawn_timer > 30:
                barrels.append(Barrel(5, 5))
                barrel_spawn_timer = 0

            for barrel in barrels:
                barrel.update()
                try:
                    stdscr.addstr(barrel.y + 2, barrel.x, "O")
                except curses.error:
                    pass

                # Collision detection
                if abs(barrel.x - player_x) <= 1 and abs(barrel.y - player_y) <= 1:
                    state = "GAME_OVER"

            # Remove barrels that fall off screen
            barrels = [b for b in barrels if b.y < len(LEVEL)]

            try:
                stdscr.addstr(player_y + 2, player_x, "M")
            except curses.error:
                pass

        elif state == "GAME_OVER":
            stdscr.addstr(sh // 2, sw // 2 - 5, "GAME OVER")
            stdscr.addstr(sh // 2 + 1, sw // 2 - 12, "Press 'r' to restart or 'q' to quit")
            key = stdscr.getch()
            if key == ord('q'):
                break
            elif key == ord('r'):
                state = "PLAYING"
                player_x = start_x
                player_y = start_y
                barrels = []
                barrel_spawn_timer = 0

        elif state == "WIN":
            stdscr.addstr(sh // 2, sw // 2 - 5, "YOU WIN!")
            stdscr.addstr(sh // 2 + 1, sw // 2 - 12, "Press 'r' to play again or 'q' to quit")
            key = stdscr.getch()
            if key == ord('q'):
                break
            elif key == ord('r'):
                state = "PLAYING"
                player_x = start_x
                player_y = start_y
                barrels = []
                barrel_spawn_timer = 0

        stdscr.refresh()

if __name__ == "__main__":
    curses.wrapper(main)

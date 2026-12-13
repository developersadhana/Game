import time
import random
from picozero import Button
from gpio_lcd import GpioLcd
from machine import Pin

# Pin connections
def make_lcd():
    return GpioLcd(rs_pin=Pin(8), enable_pin=Pin(9),
                   d4_pin=Pin(10), d5_pin=Pin(11),
                   d6_pin=Pin(12), d7_pin=Pin(13),
                   num_lines=2, num_columns=16)
time.sleep(1)  # let the LCD power up
lcd = make_lcd()
up = Button(17)
down = Button(18)
start = Button(19)

# Variables
player = '>'
block = chr(255)  # solid block
columns = 16

# Player co-ordinates
px = 2
py = 0

# Obstacle co-ordinates
obstacles = []
obs_max = 15
obs_counter = obs_max

# Game state
score = 0
game_flag = False
game_speed = 200  # lower is faster
update_time = 0


# Functions
def reset():
    global py, score, game_flag, game_speed
    global obs_counter, obs_max, update_time

    py = 0
    score = 0
    game_flag = False
    game_speed = 200
    obstacles.clear()
    obs_max = 15
    obs_counter = obs_max
    update_time = time.ticks_ms()
    lcd.clear()

def inputs():
    global py
    if up.is_pressed:
        py = 0
    elif down.is_pressed:
        py = 1

def obs_rules(new_col, new_row):
    for obs_item in obstacles:
        if abs(new_col - obs_item['col']) < 5:
            return False
    return True

def update():
    global game_flag, score, game_speed, obs_counter, obs_max

    for i in range(len(obstacles) - 1, -1, -1):
        obs_item = obstacles[i]
        obs_item['col'] -= 1

        # Collision check
        if obs_item['col'] == px and obs_item['row'] == py:
            game_flag = True
            return

        # Score check
        if obs_item['col'] < px and not obs_item.get('scored'):
            obs_item['scored'] = True
            score += 1
            # Increase difficulty with score
            if score > 7:
                if game_speed > 150:
                    game_speed -= 20
                if obs_max > 8:
                    obs_max -= 1

        # Remove off-screen obstacles
        if obs_item['col'] < 0:
            obstacles.pop(i)

    # New obstacles
    obs_counter -= 1
    if obs_counter <= 0:
        obs_counter = obs_max

        # First obstacle
        row1 = random.randint(0, 1)
        col1 = columns - 1
        if obs_rules(col1, row1):
            obstacles.append({'col': col1, 'row': row1, 'scored': False})

        # Second obstacle
        if random.randint(0, 2) != 0:
            row2 = random.randint(0, 1)
            col2 = columns - 1 + random.randint(4, 7)
            if obs_rules(col2, row2):
                obstacles.append({'col': col2, 'row': row2, 'scored': False})

        # Third obstacle
        if random.randint(0, 2) == 0:
            row3 = random.randint(0, 1)
            col3 = columns - 1 + random.randint(9, 13)
            if obs_rules(col3, row3):
                obstacles.append({'col': col3, 'row': row3, 'scored': False})

def draw():
    # Build both lines first, then overwrite the screen without clearing it, which reduces flicker
    rows = [[' '] * columns, [' '] * columns]
    rows[py][px] = player

    for obs_item in obstacles:
        if 0 <= obs_item['col'] < columns:
            rows[obs_item['row']][obs_item['col']] = block

    for row in range(2):
        lcd.move_to(0, row)
        lcd.putstr(''.join(rows[row]))

def wait_for_release():
    # Debounce check
    while start.is_pressed:
        time.sleep_ms(20)
    time.sleep_ms(50)

def disp_start():
    global lcd
    wait_for_release()
    last_refresh = None

    while not start.is_pressed:
        now = time.ticks_ms()
        # Redraw every 2 s, so the screen recovers if the LCD is switched on after the Pico has started
        if last_refresh is None or time.ticks_diff(now, last_refresh) >= 2000:
            lcd = make_lcd()
            lcd.move_to(5, 0)
            lcd.putstr("Dodge")
            lcd.move_to(0, 1)
            lcd.putstr("Press R to Start")
            last_refresh = now
        time.sleep_ms(20)

    lcd = make_lcd()
    lcd.putstr("START!")
    time.sleep(1)

def game_over():
    lcd.clear()
    lcd.move_to(3, 0)
    lcd.putstr("GAME OVER!")

    final_score_text = f"Score: {score}"
    padding = (columns - len(final_score_text)) // 2
    lcd.move_to(padding, 1)
    lcd.putstr(final_score_text)

    time.sleep_ms(500)
    wait_for_release()
    while not start.is_pressed:
        time.sleep_ms(20)


# Main loop
while True:
    disp_start()
    reset()

    while not game_flag:
        inputs()

        current_time = time.ticks_ms()
        if time.ticks_diff(current_time, update_time) >= game_speed:
            update()
            draw()
            update_time = current_time

        time.sleep_ms(20)
    game_over()

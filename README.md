# Dodge: a Raspberry Pi Pico LCD Game

A small obstacle-dodging game written in MicroPython, running on a Raspberry Pi Pico with a 16x2 character LCD (parallel)
no I2C backpack


<img width="2989" height="2296" alt="hardware_unpowered" src="https://github.com/user-attachments/assets/27c0c6bb-c178-4d66-895e-46fdccf02edd" />



<img width="4080" height="2296" alt="hardware_start_screen" src="https://github.com/user-attachments/assets/91b3ba35-17f2-457d-aea2-8f0dc39a0379" />



https://github.com/user-attachments/assets/e8c0be99-7e03-48e0-8a80-de4caeeecede




## Components

- Raspberry Pi Pico
- 16x2 LCD (HD44780-compatible)
- 3 push buttons (Up, Down, R)
- 2 switches (LCD power, backlight)
- 1 potentiometer (contrast) 10 kΩ
- 1 resistor for the backlight (220 Ω)
- Battery pack

## Connections


<img width="2800" height="1870" alt="image" src="https://github.com/user-attachments/assets/64b56d64-02c8-410c-97da-637dfeae46c7" />


No external resistors are needed for the buttons, because `picozero` enables the Pico's internal pull-ups.

## Software setup

1. Install `picozero` onto pico.
2. Set up LCD driver files `lcd_api.py` and `gpio_lcd.py` in Pico.
3. Save  the code as `main.py` in Pico to runs automatically on power-up.

## Precautions

- **Check for shorts** between neighbouring pins.
- **Always use a resistor with the backlight**, unless your LCD module is confirmed to have one built in.

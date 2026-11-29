# ESP32 Simon Says - MicroPython Code

This project was started for me to get familiar with programming an ESP32 using MicroPython. This taught me the core mechanics of the machine library for future Python projects using an ESP32.

## Electrical Design

### Breadboard Layout

(insert image here) 

I wanted to put the ESP32 directly on to the breadboard to clean up the wiring and make this a single package. To do so, I had to remove the power rails from one side of one of the breadboards so that the spacing was correct for the ESP32, leaving at least one column of pins open on either side of the ESP32 on the breadboard. 

Each LED is grounded to a ground rail and the anode is wired in series with a 330ohm resistor to GPIO Pins 2, 4, 5, and 18 on the ESP32. The buttons are tied to a common ground on the opposite power rail to the ESP32. The buttons are wired in series to GPIO pins 14, 27, 26, and 25 on the ESP32. 

## ESP32 Setup

### Installing MicroPython on ESP32

Follow the steps found here: https://micropython.org/download/ESP32_GENERIC/

### Upload code to ESP32

1. mpremote will need to be installed to upload code from the command line to the ESP32. 
'''pip install --user mpremote'''
2. CD into directory where '''memory_game_2.py''' is downloaded. 
3. In your terminal, type the following command to check the COM port of your ESP32:
'''py -m mpremote devs'''
4. Enter this command to upload '''memory_game_2.py''' to the ESP32 as '''main.py'''
'''py -m mpremote connect (com port) fs cp .\memory_game_2.py :main.py'''
5. Once uploaded, reset your ESP32 with the reset button on the board or by typing the reset command into the terminal
'''py -m mpremote connect COM4 reset''' 
6. The game should start. Have fun! 

## Game Logic

The Simon Says game randomly generates a sequence of random LED flashes that the user must replicate by pressing the corresponding buttons. 

With each button press, the corresponding LED will light up for the user to visualize their button presses. If the user enters a correct sequence, all LEDs will flash at once 10 times. Upon the first incorrect button press, the LEDs will all flash at once quickly 5 times. The game will restart after each attempt. 


"""
Simon Says Memory Game for ESP32

See README for code upload instructions and breadboard layout/information. 

"""

from machine import Pin
from time import sleep
from random import randint

led_pins = [2, 4, 5, 18]

leds = []

for pin in led_pins:
    led = Pin(pin, Pin.OUT)
    leds.append(led)

for led in leds:
    led.off()

button_pins = [14, 25, 26, 27]
buttons = []

def flash_led(index):
        leds[index].on()
        sleep(0.5)
        leds[index].off()
        sleep(0.2)

def get_button():
        while True:
            for index, button in enumerate(buttons):
                if button.value() == 0:
                    sleep(0.03)

                    if button.value() == 0:
                        leds[index].on()

                    if button.value() == 0:
                        while button.value() == 0:
                            sleep(0.01)

                        leds[index].off() 

                        return index
            sleep(0.01)                

def flash_all(times, duration):
        for flash in range(times):
            for led in leds:
                led.on()

            sleep(duration)

            for led in leds:
                led.off()

            sleep(duration)


for pin in button_pins:
    button = Pin(pin, Pin.IN, Pin.PULL_UP)
    buttons.append(button)

while True: 

    sequence = []

    for i in range(4): 
        led_flash_num = randint(0,3)
        sequence.append(led_flash_num)

    print(sequence)    

    for index in sequence:
        flash_led(index)      

    input_sequence = []

    for expected in sequence:
        player_input = get_button()
        input_sequence.append(player_input)      
        if player_input != expected:
            break
        print('Expected:', expected)
        print('Player entered:', player_input)


    if input_sequence == sequence:
        flash_all(10, 0.2)

    else: 
        flash_all(5, 0.1)
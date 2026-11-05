from time import sleep
from random import randint
from time import ticks_ms, ticks_diff
from machine import Pin, I2C
import ssd1306

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=100000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

led = Pin(2, Pin.OUT)
button = Pin(18, Pin.IN, Pin.PULL_UP)


while True: 

    if button.value() == 0:
        target = randint(1,4)

        oled.fill(0)
        oled.text("Watch!", 0,0)
        oled.show()

        for flash in range(target):
            led.value(1)
            sleep(0.3)
            led.value(0)
            sleep(0.3)

        while button.value() == 0:
            sleep(0.01)

        oled.fill(0)
        oled.text("Your Turn!", 0,0)
        oled.show()

        answer = 0
        last_press = ticks_ms()

        while ticks_diff(ticks_ms(), last_press) < 2000:

            if button.value() == 0:
                
                answer += 1 
                

                while button.value() == 0:
                    sleep(0.01)

                last_press = ticks_ms()
        print(answer)

        if answer == target:
            print('Correct!')
            oled.fill(0)
            oled.text("Correct!", 0,0)
            oled.show()
           

        else:
            print('Try again!')
            oled.fill(0)
            oled.text("Try again!", 0,0)
            oled.show()
            
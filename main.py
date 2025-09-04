from machine import Pin, ADC
import time

print("Hello, Pi Pico!")

ldr = ADC(Pin(26))
lamp = Pin(8, Pin.OUT)

while True:
    ldr_value = ldr.read_u16()  
    print(ldr_value)
    if ldr_value > 20000:
        lamp.on()
        time.sleep(0.5)
    else:
        lamp.off()
        time.sleep(0.5)

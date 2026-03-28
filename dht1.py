import os
import time
from gpiozero import LED
import board
import adafruit_dht

led = LED(18)
dhtDevice = adafruit_dht.DHT11(board.D4)
while True:
	temperature = dhtDevice.temperature
	humidity = dhtDevice.humidity
	print(f"Temp:{temprature} degree c , Humidity{humidity}")
	time.sleep(1)
	if(humidity>= 50):
		led.on()
	else:
		led.off()

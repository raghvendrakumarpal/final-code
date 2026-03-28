from gpiozero import DistanceSensor
from time import sleep 
ds = DistanceSensor(echo = 23 , trigger = 18)
while True:
	o = ds.distance
	print("{:.3f}".format(o,"meter"))
	 #sleep(1)
	if(o>=1.000):
		print("Extremely far")
		led1.on()
		led2.off()
		led3.off()
		#sleep(1)
	elif(o<=1.00 && o<=0.5):
		print("Moderately Far")
		led2.on()
		led1.off()
		led3.off()
		#sleep(1)
	else:
		print("close")
		led3.on()
		led1.off()
		led2.off()
		#sleep(1)

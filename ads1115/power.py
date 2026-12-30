#!/usr/bin/python3

def main():
	from ads1115 import ADS1115
	import time

	# Run settings
	duration = 0 # Duration in seconds to run for
	equit = False # Quit on error
	frequency = 0 # Frequency to sample at, not very accurate
	calcE = True # Calculate Energy by integration with previous time d
	
	ads = ADS1115()

	start_time = time.time()
	oldtime = start_time
	while time.time() < start_time + duration or duration == 0:
		try:
			ADC2 = ads.read(2)
			ADC3 = ads.read(3)
		except Exception as e:
			print("Failed to read")
			if equit:
				exit()

		Ibat = ((ADC2-0.33)*37.8788)
		Vbat = (ADC3*11.0)
		Pbat = Vbat * Ibat
		
		if calcE:
			Ebat = Pbat * dt
			
			newtime = time.time()
			dt = newtime - oldtime
			oldtime = newtime
			print(Vbat, Ibat, Pbat, Ebat)
		else:
			print(Vbat, Ibat, Pbat)

		if frequency:
			time.sleep(1.0 / frequency)

if __name__ == '__main__':
	main()

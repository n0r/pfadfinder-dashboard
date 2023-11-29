import time
from phue import Bridge

###PHUE Setup###
b = Bridge('192.168.0.8')

#Running for the first time uncomment #
b.connect()

b.get_api()

light_names = b.get_light_objects('name')
lights = b.lights

groups = b.groups

lightgroup_1 = 3

print (lights)
print()
print (groups)


#Commands for light control
flash_on =  {'transitiontime' : 0, 'on' : True, 'bri' : 254, 'sat' : 255, 'hue' : 1,}
flash_off = {'transitiontime' : 0, 'on' : False, 'bri' : 254, 'sat' : 255, 'hue' : 1,}
white = {'transitiontime' : 0, 'on' : False, 'bri' : 254, 'sat' : 0,}

def reset():
	reset = {'transitiontime' : 0, 'on' : False, 'bri' : 0, 'sat' : 0, 'hue' : 0,}
	b.set_light(lightgroup_1, reset)

def red():
	color = {'transitiontime' : 20, 'on' : True, 'bri' : 254, 'sat' : 254, 'hue' : 300,}
	b.set_light(lightgroup_1, color)	

class fade():


	###Colors for TheWorkshop Loop == whites##

	def color1():
		print("Color 1")
		color = {'transitiontime' : 30, 'on' : True, 'bri' : 254, 'sat' : 100, 'hue' : 45000,}
		b.set_light(lightgroup_1, color)
		time.sleep(3)

	def color2():
		print("Color 2")
		color = {'transitiontime' : 100, 'on' : True, 'bri' : 200, 'sat' : 210, 'hue' : 46000,}
		b.set_light(lightgroup_1, color)
		time.sleep(10)

	def color3():
		print("Color 3")
		color = {'transitiontime' : 50, 'on' : True, 'bri' : 180, 'sat' : 190, 'hue' : 49000,}
		b.set_light(lightgroup_1, color)
		time.sleep(5)

	def color4():
		print("Color 4")
		color = {'transitiontime' : 110, 'on' : True, 'bri' : 254, 'sat' : 120, 'hue' : 40000,}
		b.set_light(lightgroup_1, color)
		time.sleep(1.1)

	def color5():
		print("Color 5")
		color = {'transitiontime' : 30, 'on' : True, 'bri' : 220, 'sat' : 80, 'hue' : 50000,}
		b.set_light(lightgroup_1, color)
		time.sleep(3)

	def color6():
		print("Color 6")
		color = {'transitiontime' : 50, 'on' : True, 'bri' : 254, 'sat' : 50, 'hue' : 40000,}
		b.set_light(lightgroup_1, color)
		time.sleep(5)

	def color7():
		print("Color 7")
		color = {'transitiontime' : 150, 'on' : True, 'bri' : 200, 'sat' : 80, 'hue' : 41000,}
		b.set_light(lightgroup_1, color)
		time.sleep(15)

	def gelb():
		color = {'transitiontime' : 10, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 9000}
		b.set_light(lightgroup_1, color)
		time.sleep(1)



	###Colors for The Verbund Loop == reds##

	def tvlr1():
		color = {'transitiontime' : 100, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 100}
		b.set_light(lightgroup_1, color)
		time.sleep(10)

	def tvlr2():
		color = {'transitiontime' : 20, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 500}
		b.set_light(lightgroup_1, color)
		time.sleep(2)

	def tvlr3():
		color = {'transitiontime' : 30, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 2500}
		b.set_light(lightgroup_1, color)
		time.sleep(3)

	def tvlr4():
		color = {'transitiontime' : 10, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 4500}
		b.set_light(lightgroup_1, color)
		time.sleep(1)

	def tvlr5():
		color = {'transitiontime' : 15, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 5500}
		b.set_light(lightgroup_1, color)
		time.sleep(1.5)

	###Colors for The Bright Verbund Loop == reds bright##

	def tvlrb1():
		color = {'transitiontime' : 100, 'on' : True, 'bri' : 255, 'sat' : 180, 'hue' : 100}
		b.set_light(lightgroup_1, color)
		time.sleep(10)

	def tvlrb2():
		color = {'transitiontime' : 20, 'on' : True, 'bri' : 255, 'sat' : 180, 'hue' : 500}
		b.set_light(lightgroup_1, color)
		time.sleep(2)

	def tvlrb3():
		color = {'transitiontime' : 30, 'on' : True, 'bri' : 255, 'sat' : 180, 'hue' : 2500}
		b.set_light(lightgroup_1, color)
		time.sleep(3)

	def tvlrb4():
		color = {'transitiontime' : 10, 'on' : True, 'bri' : 255, 'sat' : 180, 'hue' : 4500}
		b.set_light(lightgroup_1, color)
		time.sleep(1)

	def tvlrb5():
		color = {'transitiontime' : 15, 'on' : True, 'bri' : 255, 'sat' : 180, 'hue' : 5500}
		b.set_light(lightgroup_1, color)
		time.sleep(1.5)



class waft:
	def intensity1():
		print("waft int. 1")
		for i in range(1):
			dark = {'transitiontime' : 7, 'on' : True, 'bri' : 125,}
			b.set_light(lightgroup_1, dark)
			time.sleep(0.75)
			bright = {'transitiontime' : 7, 'on' : True, 'bri' : 254,}
			b.set_light(lightgroup_1, bright)
			time.sleep(0.75)

	def intensity2():
		print("waft int. 2")
		for i in range(1):
			dark = {'transitiontime' : 8, 'on' : True, 'bri' : 80,}
			b.set_light(lightgroup_1, dark)
			time.sleep(0.8)
			bright = {'transitiontime' : 8, 'on' : True, 'bri' : 254,}
			b.set_light(lightgroup_1, bright)
			time.sleep(1)

	def intensity3():
		print("waft int. 3")
		for i in range(1):
			dark = {'transitiontime' : 6, 'on' : True, 'bri' : 20,}
			b.set_light(lightgroup_1, dark)
			time.sleep(0.6)
			bright = {'transitiontime' : 6, 'on' : True, 'bri' : 254,}
			b.set_light(lightgroup_1, bright)
			time.sleep(0.8)

class colors:
	def red():
		color = {'transitiontime' : 20, 'on' : True, 'bri' : 254, 'sat' : 254, 'hue' : 100,}
		b.set_light(lightgroup_1, color)
		time.sleep(2)

	def white():
		color = {'transitiontime' : 20, 'on' : True, 'bri' : 255, 'sat' : 80, 'hue' : 41000,}
		b.set_light(lightgroup_1, color)

	def gelb():
		color = {'transitiontime' : 20, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 9000}
		b.set_light(lightgroup_1, color)

	def gruen():
		color = {'transitiontime' : 20, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 27000}
		b.set_light(lightgroup_1, color)

	def lila():
		color = {'transitiontime' : 20, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 54000}
		b.set_light(lightgroup_1, color)

	def blau():
		color = {'transitiontime' : 20, 'on' : True, 'bri' : 255, 'sat' : 255, 'hue' : 46000}
		b.set_light(lightgroup_1, color)

	def off():
		color = {'transitiontime' : 20, 'on' : False,}
		b.set_light(lightgroup_1, color)



class scenes:
	
	def theverbundl(q, x):
		while True:
			fade.tvlr3()
			fade.tvlr1()
			fade.tvlr4()
			waft.intensity2()
			fade.tvlr2()
			fade.tvlr1()
			fade.tvlr5()
			fade.tvlr3()
			waft.intensity1()
			fade.tvlr4()

	def theverbundlb(q, x):
		while True:
			fade.tvlrb3()
			fade.tvlrb1()
			fade.tvlrb4()
			waft.intensity2()
			fade.tvlrb2()
			fade.tvlrb1()
			fade.tvlrb5()
			fade.tvlrb3()
			waft.intensity1()
			fade.tvlrb4()
			

	def workshops(q, x):
		while True:
			fade.color1()
			fade.color7()
			waft.intensity2()
			fade.color2()
			fade.color6()
			fade.color1()
			waft.intensity3()
			fade.color5()
			fade.color2()
			fade.color1()
			fade.color4()
			waft.intensity3()
			fade.color3()
			fade.color3()
			fade.color2()
			fade.color1()
			fade.color5()
			waft.intensity2()

	def workshopsb(q, x):
		while True:
			colors.white()
			time.sleep(15)
			waft.intensity2()
			colors.white()
			time.sleep(25)
			waft.intensity2()

	def alarm(q, x):
		while True:
			fade.gelb()
			waft.intensity3()
			time.sleep(1)



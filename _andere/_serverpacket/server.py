#! /usr/bin/env python

import time
import socket
import phueduz
from multiprocessing import Process, Queue


###Some Variables###
p10 = 0
##Socket##
quelle = '127.0.0.1'
port = 3363
receive = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
receive.bind((quelle,port))

def empfange():
    while True:
        data, addr = receive.recvfrom(1024)
        return data

def test(q, x):
    while (True):
    	print("HI")
    	time.sleep(2)

while True:
    #inp = str(input())
    inp = empfange().decode("utf-8")
    print (inp)

    if p10 == 1:
    	p.kill()


    if inp == "theverbundl":
        inp = ""

        queue = Queue()
        p = Process(target=phueduz.scenes.theverbundl, args=(queue, 1))
        p.start()
        p10 = 1

    if inp == "theverbundlb":
        inp = ""

        queue = Queue()
        p = Process(target=phueduz.scenes.theverbundlb, args=(queue, 1))
        p.start()
        p10 = 1


    if inp == "workshops":
    	inp = ""

    	queue = Queue()
    	p = Process(target=phueduz.scenes.workshops, args=(queue, 1))
    	p.start()
    	p10 = 1

    if inp == "workshopsb":
        inp = ""

        queue = Queue()
        p = Process(target=phueduz.scenes.workshopsb, args=(queue, 1))
        p.start()
        p10 = 1



    if inp == "alarm":
        inp = ""

        queue = Queue()
        p = Process(target=phueduz.scenes.alarm, args=(queue, 1))
        p.start()
        p10 = 1

    elif inp == "l2":
    	phueduz.colors.red()
    
    elif inp == "red":
        phueduz.colors.red()

    elif inp == "white":
        phueduz.colors.white()

    elif inp == "gelb":
        phueduz.colors.gelb()

    elif inp == "gruen":
        phueduz.colors.gruen()

    elif inp == "lila":
        phueduz.colors.lila()

    elif inp == "blau":
        phueduz.colors.blau()

    elif inp == "off":
        phueduz.colors.off()

    else:
        pass
        #print("wrong input")

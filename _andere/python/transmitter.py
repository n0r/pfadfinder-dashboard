#!usr/bin/env python

import socket
Ziel = '127.0.0.1'
Port = 3363

s_udp_sock = socket.socket( socket.AF_INET,  socket.SOCK_DGRAM )

print ('##########DIES IST DER Sender########')    
print ('Neue Verbindung:')
print ('Ziel=',Ziel)
print ('Port=',Port)

def sende(nachricht):
    print ("Neue Nachricht: ", nachricht)
    s_udp_sock.sendto(nachricht.encode(), (Ziel,Port))

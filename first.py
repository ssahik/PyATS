from genie.testbed import load

tb = load('devices.yaml')

dev = tb.devices['NX1']
dev.connect()

p1 = dev.parse('show version')
print(p1)   
dev.disconnect()    


import paho.mqtt.publish as publish

#replace these values with your MQTT broker's address and the cannel you want to publish to 
mqtt_broker_address = "192.168.2.106"
mqtt_channel = "pi"

#message to be sent
message = " Hallo, Tadeus!! "

#Pubish the message
publish.single(mqtt_channel, message, hostname=mqtt_broker_address)
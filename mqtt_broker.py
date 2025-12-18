import paho.mqtt.client as mqtt
#import paho.mqtt.publish as publish


def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {rc}")
    client.subscribe("pi")
    #client.subscribe("ali")

def on_message(client, userdata, msg):
    print(f"Received message on topic {msg.topic}: {msg.payload}")
    #if msg.topic=="ali":
    #    publish.single("handy", "hallo", "192.168.2.100")

    # add your command handling logic here

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("localhost", 1883, 60) # repalce with your MQTT broker's Address
print("Listening Forever")
try:
    client.loop_forever()
except:
    print("Somthing Happened Connecting to the Broker!")
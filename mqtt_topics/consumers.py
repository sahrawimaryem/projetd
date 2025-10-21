import json
from mqttasgi.consumers import MqttConsumer

class MyMqttConsumer(MqttConsumer):

    async def connect(self):
        await self.subscribe('sensor/temperature',2)

    async def receive(self,mqtt_message):
        print('Received a message at topic:',mqtt_message['topic'])
        print("whith payload",mqtt_message['payload'])
        print('And Qos',mqtt_message['qos'])
        pass

    async def disconnect(self):
        await self.unsubscribe('sensor/temperature')
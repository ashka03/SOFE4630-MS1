from google.cloud import pubsub_v1      # pip install google-cloud-pubsub  ##to install
import glob                             # for searching for json file 
import json
import os 
import time

# Search the current directory for the JSON file (including the service account key) 
# to set the GOOGLE_APPLICATION_CREDENTIALS environment variable.
files=glob.glob("*.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"]=files[0];

# Google Cloud Credentials
project_id = "milestone1-485721";
topic_name = "labelsTopic";
subscription_id = "labelsTopic-sub";

# Create a subscriber client
subscriber = pubsub_v1.SubscriberClient()
subscription_path = subscriber.subscription_path(project_id, subscription_id)
topic_path = 'projects/{}/topics/{}'.format(project_id,topic_name);

# Handle incoming messages
def callback(message):
    print(f"Received message: {message.data}")
    #message.ack()


# Subscribe to the topic
subscriber.subscribe(subscription_path, callback=callback)

# Keep listening for messages
print("Listening for messages...")
try:
    while True:
        time.sleep(5)
except KeyboardInterrupt:
    print("Exiting...")
    subscriber.close()

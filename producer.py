from google.cloud import pubsub_v1      # pip install google-cloud-pubsub  ##to install
import glob                             # for searching for json file 
import json
import os 
import numpy as np                      # pip install numpy    ##to install
import csv

# Search the current directory for the JSON file (including the service account key) 
# to set the GOOGLE_APPLICATION_CREDENTIALS environment variable.
files=glob.glob("*.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"]=files[0];

# Set the project_id with your project ID
project_id="milestone1-485721";
topic_name = "labelsTopic";   # change it for your topic name if needed

# create a publisher and get the topic path for the publisher
publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(project_id, topic_name)

# Read the CSV file
with open("Labels.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        # Convert row (dictionary) to JSON string
        message_json = json.dumps(row)
        message_bytes = message_json.encode("utf-8")

        # Publish message
        future = publisher.publish(topic_path, message_bytes)
        future.result()

        print(f"Published message: {row}")

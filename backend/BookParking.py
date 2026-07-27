import json
import boto3
from datetime import datetime

# AWS Services
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ParkingBookings')

sqs = boto3.client('sqs')

QUEUE_URL = "https://sqs.ap-south-1.amazonaws.com/972050063803/ParkingNotificationQueue"


def lambda_handler(event, context):

    body = json.loads(event['body'])

    vehicle_number = body['vehicleNumber']
    driver_name = body['driverName']
    phone = body['phone']
    vehicle_type = body['vehicleType']
    slots = ["A1","A2","A3","A4","A5","B1","B2","B3","B4","B5"]

response = table.scan()
booked_slots = [item.get("ParkingSlot") for item in response.get("Items", [])]

parking_slot = None
for slot in slots:
    if slot not in booked_slots:
        parking_slot = slot
        break

if parking_slot is None:
    return {
        "statusCode": 400,
        "body": json.dumps({"message":"Parking Full"})
    }

    booking_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    item = {
        "VehicleNumber": vehicle_number,
        "DriverName": driver_name,
        "Phone": phone,
        "VehicleType": vehicle_type,
        "ParkingSlot": parking_slot,
        "BookingTime": booking_time,
        "Status": "Booked"
    }

    table.put_item(Item=item)

    sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(item)
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Parking Booked Successfully"
        })
    }
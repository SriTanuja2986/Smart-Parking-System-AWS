import json
import boto3

sns = boto3.client('sns')

TOPIC_ARN = "arn:aws:sns:ap-south-1:972050063803:ParkingNotifications"

def lambda_handler(event, context):

    for record in event['Records']:

        booking = json.loads(record['body'])

        message = f"""
🚗 Smart Parking Booking Confirmation

Vehicle Number : {booking['VehicleNumber']}
Driver Name    : {booking['DriverName']}
Phone          : {booking['Phone']}
Vehicle Type   : {booking['VehicleType']}
Parking Slot   : {booking['ParkingSlot']}
Booking Time   : {booking['BookingTime']}

Status : {booking['Status']}

Thank you for using Smart Parking System.
"""

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject="Parking Booking Confirmation",
            Message=message
        )

    return {
        "statusCode": 200,
        "body": "Notification Sent Successfully"
    }
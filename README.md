# 🚗 Smart Parking System using AWS Serverless Architecture

## 📌 Project Overview

This project is a cloud-based Smart Parking System built using AWS Serverless services. It allows users to book parking slots through a REST API, stores booking details in Amazon DynamoDB, and automatically sends booking confirmation emails using Amazon SNS.

---

## 🚀 Features

- Book Parking Slot
- Store Booking Details in DynamoDB
- Automatic Email Notification
- REST API using API Gateway
- Serverless Architecture
- Queue-based Notification using Amazon SQS

---

## ☁️ AWS Services Used

- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon SQS
- Amazon SNS
- AWS IAM

---

## 🛠️ Tech Stack

- Python
- HTML
- CSS
- JavaScript
- AWS Cloud

---

## 📂 Project Structure

```
Smart-Parking-System-AWS
│
├── backend
│   ├── BookParking.py
│   ├── GetBookings.py
│   └── SendParkingNotification.py
│
├── frontend
├── screenshots
├── docs
└── README.md
```

---

## 🔄 Workflow

User → API Gateway → BookParking Lambda → DynamoDB → SQS → SendParkingNotification Lambda → SNS → Email Notification

---

## 👩‍💻 Author

**Tanuja**
# 📬 AWS Serverless Contact Form

A simple **serverless web application** that hosts a static website with a contact form, processes submissions using AWS services, stores them in DynamoDB, and sends email notifications with Amazon SES.

---

## 🚀 Architecture Overview

![Architecture Diagram](architecture.png)

**How it works:**  
Users submit the contact form → API Gateway → Lambda → DynamoDB (store data) → SES (send email notification).

---

## 🛠️ AWS Services Used
- **Amazon S3** → Hosts the static website (index.html)  
- **Amazon API Gateway** → REST API endpoint for form submissions  
- **AWS Lambda** → Processes form data  
- **Amazon DynamoDB** → Stores contact form submissions  
- **Amazon SES** → Sends email notifications  

## 📂 Project Files
aws-contact-form/
│── index.html # Frontend static website
│── lambda_function.py # Backend AWS Lambda function
│── README.md # Project documentation
│── architecture.png # Architecture diagram
│── screenshots/ # (Optional) console screenshots

markdown
Copy code

## ⚙️ Setup Instructions

### 1. Frontend
- Upload `index.html` to an S3 bucket.  
- Enable **Static Website Hosting**.  
- Make the bucket publicly accessible.  

### 2. Backend
- Create a **Lambda function** using `lambda_function.py`.  
- Attach IAM roles with DynamoDB + SES permissions.  
- Create a **DynamoDB table** (e.g., `Contacts`) with `id` as the partition key.  
- Set up **API Gateway** (POST method) → Lambda.  
- Enable **CORS**.  

### 3. Email Notifications
- Verify sender & recipient emails in **Amazon SES**.  
- Update variables in Lambda (`SENDER`, `RECIPIENT`).  
- Request SES production access if needed.  

---

## ✅ Example Submission
**Stored in DynamoDB:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "name": "Jane Doe",
  "email": "jane@example.com",
  "message": "Hello from my serverless contact form!"
}
Email received via SES:

vbnet
Copy code
Subject: New Contact Form Submission
From: jane@example.com
Message: Hello from my serverless contact form!
🌟 Learning Outcomes
Built and deployed a serverless web app

Integrated multiple AWS services into a working solution

Learned how to debug, connect services, and deploy in the cloud

👩‍💻 Author
Esthella Wahab
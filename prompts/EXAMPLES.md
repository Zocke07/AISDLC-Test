# AISDLC Selected Scenario Examples

**10 practical scenarios covering different industries. Each Prompt can be copied and used directly.**

---

## 📋 Scenario Index

1. [B2C E-commerce Platform](#1-b2c-e-commerce-platform-standard-shopping-website) - Standard Shopping Website
2. [Enterprise Management System](#2-enterprise-management-internal-erp-system-upgrade) - ERP System Upgrade
3. [Mobile APP](#3-mobile-app-fitness-and-health-tracking) - Fitness Tracking App
4. [Financial Technology](#4-financial-technology-mobile-banking-app) - Mobile Banking Service
5. [Education Technology](#5-education-technology-online-learning-platform) - Online Learning Platform
6. [Healthcare](#6-healthcare-hospital-information-system-his) - Hospital Information System
7. [B2B Platform](#7-b2b-platform-professional-service-matching) - Service Matching Platform
8. [Data Analytics](#8-data-analytics-business-intelligence-bi-platform) - BI Analytics Platform
9. [Internet of Things](#9-internet-of-things-iot-smart-home-app) - Smart Home Control
10. [Customer Service](#10-customer-service-ai-intelligent-customer-service-system) - AI Intelligent Customer Service

---

## 1. B2C E-commerce Platform: Standard Shopping Website

### Scenario Description
Applicable for building online shopping platforms targeting general consumers, covering the complete process from product browsing to order completion.

### Prompt Template
```
# Project: B2C E-commerce Shopping Platform Requirements Analysis

## Input Materials
- Homepage screenshot: Displaying product categories, best-sellers, search bar
- Product list page screenshot: Including filter conditions (price, brand), sorting options
- Product detail page screenshot: With product images, specification selection (size, color), "Add to Cart" button
- Shopping cart page screenshot: Listing selected products, adjustable quantity, showing total amount, "Proceed to Checkout" button

## Core Requirements
1. Membership system: Support user registration, login, view order history
2. Payment integration: Need to integrate at least three payment methods including credit card, Apple Pay, Google Pay
3. Logistics tracking: Users can view real-time logistics status on the order page
4. Backend management: Administrators need a backend to manage products, orders, and customer data

## Key KPIs
- Page load time must be under 2 seconds
- Must support at least 1,000 concurrent online browsing users

Please execute the complete AISDLC process, producing complete requirements documents including frontend and backend specifications.
```

---

## 2. Enterprise Management: Internal ERP System Upgrade

### Scenario Description
For enterprises looking to modernize legacy internal management systems (such as inventory management), focusing on data migration, performance improvement, and mobile support.

### Prompt Template
```
# Project: ERP System Modernization Upgrade

## Current Situation and Problems
Our company uses a desktop-based inventory management system that is over 10 years old, with the following issues:
1. Outdated technology: System frequently crashes, difficult to maintain
2. Complex operation: Interface not intuitive, new employees need at least one week to get started
3. Data silos: Cannot integrate with new financial software, requiring manual duplicate data entry
4. Lack of mobile support: Sales personnel cannot check inventory or place orders in real-time when outside

## Upgrade Requirements
1. Core function retention: Must fully retain existing product, purchasing, sales, and inventory management functions
2. Technical architecture: Upgrade to B/S architecture Web application with RWD support
3. Data migration: Over 500,000 historical records must be seamlessly migrated to the new system
4. Performance improvement: Response time for complex report queries must be within 5 seconds
5. API integration: Provide standard API interfaces for connecting with external financial systems

Please analyze the requirements and challenges of this system upgrade, and plan a phased implementation proposal.
```

---

## 3. Mobile APP: Fitness and Health Tracking

### Scenario Description
For developing a health management app that integrates wearable device data, provides personalized exercise plans, and social interaction features.

### Prompt Template
```
# Project: AI Fitness Tracking APP

## Core Concept
Create an intelligent fitness companion app to help users record exercise, track health data, and maintain exercise habits through social motivation.

## Main Features
1. Exercise Recording:
   - Support multiple exercise types (running, weight training, yoga)
   - Record outdoor exercise routes and data via GPS
2. Health Data Integration:
   - Integrate Apple HealthKit and Google Fit data, sync weight, heart rate, sleep data
   - Provide trend chart analysis for health data
3. Social Interaction:
   - Users can share exercise achievements on the activity feed
   - Create exercise challenge events and invite friends to participate
4. Personalized Plans:
   - Recommend weekly exercise plans based on user-set goals (weight loss, muscle building)
   - Establish achievement badge system to motivate users to reach goals

## Technical Requirements
- Support both iOS and Android platforms
- Need offline functionality to record exercise even without network

Please analyze the detailed requirements for this fitness APP, especially the user experience and backend data processing aspects.
```

---

## 4. Financial Technology: Mobile Banking App

### Scenario Description
For developing secure mobile banking applications, focusing on transaction security, regulatory compliance, and integration with bank core systems.

### Prompt Template
```
# Project: Mobile Banking App Core Function Development

## Project Type: Mobile Financial Service Application

## Input Materials
- Design mockup screenshot 1 (Homepage): Displaying account overview, balance, quick function entries (transfer, payment)
- Design mockup screenshot 2 (Transfer page): Including recipient selection, amount input, transfer description field

## Core Requirements
1. Account management: Users can check account balance and transaction details for the last six months
2. Transfer function: Support bank account transfers and save frequent recipients
3. Security mechanism:
   - Login must support biometric authentication (fingerprint/face)
   - All transactions over 1,000 require secondary verification via SMS OTP
4. Regulatory compliance: System design must comply with financial regulatory information security standards and personal data protection laws

## Technical Requirements
- Ensure 99.99% system availability
- All sensitive data must be fully encrypted during transmission and storage

Please execute the complete AISDLC process, producing system requirements documents (SRD) conforming to financial-grade security standards.
```

---

## 5. Education Technology: Online Learning Platform

### Scenario Description
For building online education platforms for corporate training or public courses, covering course management, student interaction, and learning effectiveness analysis.

### Prompt Template
```
# Project: Enterprise Online Learning Platform (LMS)

## Goal
Create an online learning platform for enterprises to provide employee skills training and knowledge management.

## Main Features
1. Course Management:
   - Administrators can upload multimedia course content (videos, PDFs, presentations)
   - Can plan "learning paths" for course series
2. Student Features:
   - Students can watch course videos, take notes, track learning progress
   - After completing courses, can take online tests and automatically receive electronic certificates upon passing
3. Interaction Design:
   - Each course has a dedicated discussion forum for Q&A between students and instructors
4. Data Analytics:
   - Managers can view learning effectiveness reports including completion rates and test scores

## Technical Requirements
- Video content must use streaming services and support automatic quality switching
- System must support Single Sign-On (SSO) integration with existing enterprise Human Resource Information Systems (HRIS)

Please analyze the requirements for this online learning platform and design its system architecture.
```

---

## 6. Healthcare: Hospital Information System (HIS)

### Scenario Description
For developing or upgrading hospital internal management systems, focusing on medical process integration, data accuracy, regulatory compliance, and system stability.

### Prompt Template
```
# Project: Next-Generation Hospital Information System (HIS)

## Project Type: Hospital Management Information System

## Core Module Requirements
1. Outpatient Management: Integrate the flow of online registration, doctor consultation, electronic medical records, prescription issuance, and test orders
2. Inpatient Management: Cover the complete process from admission registration, nursing records, bed management to discharge settlement
3. Pharmacy Management: Manage drug inventory, automatically check drug interactions in prescriptions, and provide medication safety alerts
4. Test Reports: Integrate laboratory equipment so doctors can view images (such as X-rays) and test reports in real-time

## Key Requirements
1. Regulatory Compliance: System must fully comply with medical regulations, health insurance standards, and patient privacy protection (HIPAA) standards
2. Data Standards: Must support international medical information exchange standards such as HL7 and DICOM
3. System Stability: Require 7x24 hour uninterrupted service with comprehensive disaster recovery plans
4. Information Security: Need to establish strict access control mechanisms to ensure only authorized personnel can access patient data

Please execute the complete AISDLC process, producing professional and reliable medical system requirements and design solutions.
```

---

## 7. B2B Platform: Professional Service Matching

### Scenario Description
For building two-sided marketplace platforms connecting service providers and demand parties, such as designer freelance platforms or enterprise procurement platforms.

### Prompt Template
```
# Project: B2B Design Service Matching Platform

## Core Concept
Build a platform where enterprises needing design services (demand side) can find and hire professional designers (service side).

## Two-Sided Feature Requirements
1. Demand Side Features:
   - Can post design project requirements including detailed descriptions, budget range, and timeline
   - Can search and browse designers' portfolios and reviews
   - Can securely pay through the platform (milestone payments)
2. Service Side Features:
   - Can create personalized portfolio pages showcasing past cases
   - Can submit quotes and proposals for projects of interest
   - Can communicate with clients, deliver files, and receive payments through the platform
3. Platform Core Mechanisms:
   - Establish two-way rating and scoring system
   - Provide project progress tracking and dispute resolution mechanisms

## Business Model
- Charge service providers 15% transaction commission
- Provide paid project promotion services to demand side

Please analyze the requirements for this B2B platform, with special attention to transaction flow and trust mechanism design.
```

---

## 8. Data Analytics: Business Intelligence (BI) Platform

### Scenario Description
For integrating multiple internal and external enterprise data sources, building a business intelligence platform that provides visual reports and data insights.

### Prompt Template
```
# Project: Retail Sales Data Analytics Platform (BI)

## Background
Company has multiple sales channels (physical stores, official website, social e-commerce), with data scattered across different systems, hoping to integrate analysis for decision making.

## Data Sources
1. Store POS System: Daily sales details, member data
2. Official Website E-commerce Database: Online orders, user browsing behavior
3. Social Platform APIs: Advertising performance data (reach, clicks, conversions)

## Analysis Requirements
1. Sales Analysis Dashboard:
   - Real-time display of sales performance and achievement rates across channels
   - Provide product sales rankings, hot-selling time period analysis
2. Customer Analysis Dashboard:
   - Analyze customer profiles (age, gender, region)
   - Calculate Customer Lifetime Value (LTV) and repurchase rate
3. Marketing Campaign Analysis:
   - Evaluate ROI of different advertising campaigns

## User Roles
- Senior Executives: View integrated business dashboards
- Marketing Personnel: Deep analysis of advertising effectiveness and customer behavior

Please analyze the requirements for this data analytics platform and design its data warehouse architecture and ETL processes.
```

---

## 9. Internet of Things (IoT): Smart Home App

### Scenario Description
For developing a central control app capable of controlling and managing various smart home devices, emphasizing device pairing, scenario modes, and automation.

### Prompt Template
```
# Project: Smart Home Control Center App

## Core Features
1. Device Management:
   - Support quick addition of smart devices via Wi-Fi and Bluetooth (such as smart bulbs, outlets, cameras)
   - View real-time online status of all devices in the app and perform remote control
2. Scenario Modes:
   - Allow users to customize scenario modes, such as "Home Mode" (auto turn on lights, air conditioning), "Sleep Mode" (turn off all lights, activate security)
   - Provide one-tap scenario activation functionality
3. Automation Rules:
   - Users can set automation trigger conditions, such as "When temperature exceeds 28°C, automatically turn on air conditioning" or "Every day at 7 AM, automatically open curtains"
4. Family Sharing:
   - Head of household can invite family members to join and set different members' device control permissions

## Technical Requirements
- Must support Matter smart home standard to ensure cross-brand device compatibility
- Backend must stably handle large-scale device real-time status updates and command delivery

Please analyze the requirements for this smart home App and design its communication protocols with IoT devices.
```

---

## 10. Customer Service: AI Intelligent Customer Service System

### Scenario Description
For building intelligent customer service systems integrating multiple channels (website, app, social media), using AI to automatically reply to common questions and assist human customer service.

### Prompt Template
```
# Project: AI Intelligent Customer Service System

## Goal
Build an integrated platform that can automatically respond to customer inquiries 24/7 and seamlessly transfer to human customer service when necessary.

## Core Features
1. AI Chatbot:
   - Deploy on official website and app, capable of understanding natural language and answering common questions based on knowledge base (e.g., shipping, return policy)
   - When AI cannot answer, automatically transfer the conversation to online human customer service
2. Multi-Channel Integration:
   - Unify receiving customer messages from website, email, Facebook Messenger into a single backend
3. Customer Service Workstation:
   - Human customer service can view complete customer conversation history in the backend
   - System needs to provide canned messages, customer tags, and other functions to improve efficiency
4. Knowledge Base Management:
   - Provide an interface for non-technical personnel to easily add, edit, and manage knowledge base content that AI replies are based on
5. Data Analytics:
   - Statistics on most frequently asked questions, AI answer resolution rate, customer service handling time, and other key metrics

Please analyze the requirements for this intelligent customer service system and recommend suitable Natural Language Processing (NLP) model architecture.
```

---

## 💡 Usage Tips

### How to Use These Examples

1. **Copy Directly**: Choose the scenario closest to your needs and copy the Prompt directly
2. **Modify and Adjust**: Modify details according to your actual situation
3. **Supplement Materials**: If you have screenshots, remember to describe screenshot content in the Prompt
4. **Clarify Goals**: Explain who your users are and what the main goals are

### Example Combination Usage

You can also combine multiple scenarios:

```
I need to develop a system combining the following two scenarios:
1. [Core features from Scenario A]
2. [Specific requirements from Scenario B]

Please help me analyze the integrated requirements.
```

---

**Return to** [START.md](START.md) for the Quick Start Guide

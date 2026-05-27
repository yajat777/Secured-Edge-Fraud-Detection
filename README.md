#  Secured Edge-Based Fraud Detection using ML and Blockchain

A lightweight and secure fraud detection system that combines **Machine Learning**, **Blockchain**, and **Edge Computing** to detect fraudulent financial transactions in real time.

This project is designed to run efficiently on devices like **Raspberry Pi**, enabling fast and offline fraud verification with reduced cloud dependency.

---

#  Project Overview

Traditional fraud detection systems often rely heavily on cloud infrastructure, causing higher latency and privacy concerns.  
This project solves that problem by using:

-  Machine Learning for fraud prediction
-  Blockchain for secure transaction logging
- Edge Computing for faster local processing
-  Raspberry Pi support for lightweight deployment

The system predicts whether a transaction is fraudulent and securely stores transaction details using blockchain concepts.

---

#  Features

 Real-time fraud transaction detection  
 Blockchain-based secure transaction records  
 Edge-device compatible architecture  
 Offline/low-latency processing  
 Lightweight ML model for efficient execution  
 Simple web interface using Flask  
 Secure and tamper-resistant transaction verification  

---

#  Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web framework |
| Random Forest | Machine Learning model |
| Blockchain | Secure transaction storage |
| Raspberry Pi | Edge computing device |
| HTML/CSS | Frontend interface |
| Pickle (.pkl) | Model serialization |

---

# Machine Learning Model

The fraud detection system uses a **Random Forest Classifier** trained on transaction-related features.

### Model Responsibilities:
- Analyze transaction patterns
- Detect suspicious activities
- Predict fraudulent transactions
- Generate trust-based outputs

---

#  Blockchain Integration

The blockchain module ensures:
- Secure transaction logging
- Tamper-resistant records
- Transparent verification process
- Enhanced trust and data integrity

Each verified transaction is stored as a block containing:
- Transaction details
- Timestamp
- Previous hash
- Current hash

---

#  Edge Computing with Raspberry Pi

The project is optimized for Raspberry Pi deployment to achieve:

- Faster response time
- Reduced internet dependency
- Local processing capability
- Better privacy and security

This makes the system suitable for:
- ATMs
- Banking kiosks
- Smart payment systems
- IoT financial devices

---

#  Project Structure

```bash
Secured-Edge-Fraud-Detection/
│
├── app.py                 # Main Flask application
├── trust.py              # Trust score and fraud logic
├── blockchain.py         # Blockchain implementation
├── model.pkl             # Trained ML model
│
├── templates/
│   ├── index.html
│   └── blockchain.html
│
└── __pycache__/
```

---

# How to Run the Project

##  Clone Repository

```bash
git clone https://github.com/yajat777/Secured-Edge-Fraud-Detection.git
```

##  Open Project Folder

```bash
cd Secured-Edge-Fraud-Detection
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

##  Run Application

```bash
python app.py
```

##  Open in Browser

```txt
http://127.0.0.1:5000
```

---

# System Workflow

1. User enters transaction details  
2. ML model analyzes transaction  
3. Fraud probability is calculated  
4. Transaction trust score is generated  
5. Blockchain stores verified transaction  
6. Final result displayed on web interface  

---

#  Future Enhancements

- Deep Learning based fraud detection
- Transfer Learning integration
- Real-time cloud synchronization
- Enhanced blockchain consensus
- Live transaction monitoring dashboard
- Mobile application integration



Example:
- Home Page
- Fraud Detection Result
- Blockchain Ledger Page
- Raspberry Pi Deployment

---

#  Author

### Yajat Agarwal

B.Tech Minor Project-II  
Secured Edge-Based Fraud Detection using ML and Blockchain

---

#  License

This project is developed for educational and academic purposes.

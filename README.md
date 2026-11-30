

# Python DDoS Detection System

## Project Description
This project detects suspicious network traffic using Python.
It reads network traffic data from a CSV file and identifies
potential DDoS traffic based on request and connection limits.

## Features
- Reads traffic data from CSV files.
- Checks requests per minute.
- Checks number of connections.
- Identifies suspicious traffic.
- Displays normal traffic.

## Technologies Used
- Python
- CSV Module
- GitHub

## Project Files
- Detector.py
- sample_traffic.csv
- README.md

## How to Run
1. Install Python.
2. Download the project files.
3. Keep Detector.py and sample_traffic.csv in the same folder.
4. Run the following command:

python Detector.py

## Detection Rules
- Requests greater than 1000 are suspicious.
- Connections greater than 500 are suspicious.
- Otherwise, traffic is normal.

## Sample Output
Python DDoS Detection System
-----------------------------------
192.168.1.1 NORMAL TRAFFIC
192.168.1.2 SUSPICIOUS TRAFFIC
192.168.1.3 NORMAL TRAFFIC
192.168.1.4 SUSPICIOUS TRAFFIC
192.168.1.5 NORMAL TRAFFIC

## Author
Python Developer

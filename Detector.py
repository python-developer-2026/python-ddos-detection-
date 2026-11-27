
import csv

def detect_traffic(filename):
    print("Python DDoS Detection System")
    print("-" * 35)

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            ip = row["ip_address"]
            requests = int(row["requests_per_minute"])
            connections = int(row["connections"])

            if requests > 1000 or connections > 500:
                status = "SUSPICIOUS TRAFFIC"
            else:
                status = "NORMAL TRAFFIC"

            print(ip, status)


if __name__ == "__main__":
    detect_traffic("sample_traffic.csv")
  

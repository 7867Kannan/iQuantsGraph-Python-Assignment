import requests
import csv
import logging
from pathlib import Path


# File paths
BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "ips.txt"
OUTPUT_FILE = BASE_DIR / "ip_locations.csv"
LOG_FILE = BASE_DIR / "ip_lookup.log"


# 1. Read IP addresses
def read_ips():

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]

    except OSError as error:
        print("Error reading ips.txt:", error)
        logging.error("File reading failed: %s", error)
        return None


# 2. Get city information
def get_city(ip):

    url = f"https://ipinfo.io/{ip}/geo"
    status_code = "N/A"

    try:
        response = requests.get(url, timeout=10)

        status_code = response.status_code

        response.raise_for_status()

        data = response.json()

        if not isinstance(data, dict):
            return "Unknown", status_code, "Invalid response format"

        city = data.get("city")

        if not isinstance(city, str) or not city.strip():
            return "Unknown", status_code, "City not found"

        return city.strip(), status_code, None

    except requests.exceptions.Timeout:
        return "Unknown", status_code, "Request timed out"

    except requests.exceptions.HTTPError as error:
        return "Unknown", status_code, f"HTTP error: {error}"

    except ValueError:
        return "Unknown", status_code, "Invalid JSON response"

    except requests.exceptions.RequestException as error:
        return "Unknown", status_code, f"Request failed: {error}"

    except Exception as error:
        return "Unknown", status_code, f"Unexpected error: {error}"


# 3. Process IP addresses
def process_ips(ips):

    results = []

    for ip in ips:

        city, status, error = get_city(ip)

        results.append([ip, city])

        if error is None:
            logging.info("IP=%s | STATUS=%s | CITY=%s", ip, status, city)
            print(f"{ip} -> {city}")

        else:
            logging.error("IP=%s | STATUS=%s | ERROR=%s", ip, status, error)
            print(f"{ip} -> Unknown")

    return results


# 4. Write results to CSV file
def write_csv(results):

    try:
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            writer.writerow(["ip", "city"])
            writer.writerows(results)

        logging.info("CSV file created successfully.")
        print("\nCSV file created successfully.")

        return True

    except OSError as error:

        logging.error("CSV writing failed: %s", error)
        print("\nError writing CSV file:", error)

        return False


# 5. Main function
def main():

    # Configure logging
    logging.basicConfig(
        filename=LOG_FILE,
        filemode="w",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8",
        force=True
    )

    print("Starting IP Geolocation Lookup...\n")

    ips = read_ips()

    if ips is None:
        return

    results = process_ips(ips)

    if write_csv(results):

        print("\nIP Geolocation Lookup Completed.")
        print("Total IP addresses:", len(ips))

    else:

        print("\nIP Geolocation Lookup Failed.")

if __name__ == "__main__":
    main()
# Task 2 – IP Geolocation and Logging

## 1. Project Description

This Python program retrieves city information for ten IP addresses using the ipinfo.io API.

It reads IP addresses from a text file, sends API requests and saves the results in a CSV file.

It also records the request status and results in a log file.

## 2. Technologies Used

- Python 3
- Requests
- CSV
- Logging

## 3. Files Included

- `ip_lookup.py` – Main Python program.
- `ips.txt` – Contains the ten IP addresses.
- `ip_locations.csv` – Stores IP addresses and their city information.
- `ip_lookup.log` – Stores request details and errors.
- `README.md` – Project information and instructions.

## 4. Installation

Install the required packages from the main project folder:

```bash
pip install -r requirements.txt
```

If you are already inside the `task2-iplookup` folder, use:

```bash
pip install -r ..\requirements.txt
```

The project uses the Requests library to communicate with the API.

## 5. How to Run

Open the terminal inside the `task2-iplookup` folder.

Execute:

```bash
python ip_lookup.py
```

## 6. Input

The program reads IP addresses from `ips.txt`.

The IP addresses are read at runtime and are not duplicated inside the Python program.

## 7. How the Program Works

1. Reads IP addresses from `ips.txt`.
2. Sends GET requests to the ipinfo.io API.
3. Receives geographical information in JSON format.
4. Extracts the city name from the response.
5. Uses `Unknown` when city information is unavailable.
6. Saves the results in `ip_locations.csv`.
7. Records request details in `ip_lookup.log`.

## 8. Output Files

### ip_locations.csv

Contains two columns:

- `ip`
- `city`

### ip_lookup.log

Records the timestamp, IP address, HTTP status and city or error reason for each lookup.

## 9. Error Handling

The program handles:

- Request timeouts.
- HTTP errors.
- Missing city information.
- Invalid JSON responses.
- Unexpected API responses.
- Other request failures.

If an individual request fails, the program records `Unknown` as the city and continues processing the remaining IP addresses.

## 10. Design Decisions

- IP addresses are stored separately in `ips.txt`.
- Requests is used to send HTTP GET requests.
- CSV is used to store the results.
- Logging is used to record successful and failed lookups.
- A timeout is used to prevent requests from waiting indefinitely.

## 11. Time Spent

Time spent on this task: 7 hours.

## 12. Conclusion

This project demonstrates Python file handling, API requests, JSON processing, CSV writing, exception handling and logging.
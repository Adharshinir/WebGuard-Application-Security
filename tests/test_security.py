
import requests
import time

BASE_URL = "http://localhost:8080"

def test_request(name, response, expected):
    result = "PASS" if response.status_code == expected else "FAIL"
    print(f"{result} | {name} | Expected: {expected}, Got: {response.status_code}")

print("\n========== WEBGUARD SECURITY TESTS ==========\n")

# 1. Normal website request
r = requests.get(BASE_URL + "/")
test_request("Normal home page", r, 200)

# 2. Sensitive path blocking
r = requests.get(BASE_URL + "/.env")
test_request("Block .env path", r, 403)

r = requests.get(BASE_URL + "/wp-admin")
test_request("Block wp-admin path", r, 403)

# 3. Suspicious User-Agent blocking
r = requests.get(
    BASE_URL + "/",
    headers={"User-Agent": "sqlmap/1.7"}
)
test_request("Block sqlmap User-Agent", r, 403)

# 4. Invalid HTTP method
r = requests.put(BASE_URL + "/")
test_request("Block PUT method", r, 405)

# 5. Oversized request body
r = requests.post(
    BASE_URL + "/search",
    data={"q": "A" * 20000}
)
test_request("Block oversized request", r, 413)

# 6. SQL injection-like search input
r = requests.get(
    BASE_URL + "/search",
    params={"q": "' OR '1'='1"}
)
test_request("SQL injection-like search input", r, 200)

# 7. Login rate limiting
print("\nTesting login rate limit...")

rate_responses = []

for i in range(10):
    r = requests.get(BASE_URL + "/login")
    rate_responses.append(r.status_code)
    print(f"Login request {i + 1}: HTTP {r.status_code}")
    time.sleep(0.1)

if 429 in rate_responses:
    print("PASS | Login rate limiting | HTTP 429 detected")
else:
    print("FAIL | Login rate limiting | No HTTP 429 detected")

print("\n========== TESTING COMPLETE ==========\n")

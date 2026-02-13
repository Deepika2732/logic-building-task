print("--- 1. User Login Check ---")
username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Invalid Credentials")


print("\n--- 2. Pass / Fail Analyzer ---")
marks = [45, 78, 90, 33, 60]
pass_count = 0
fail_count = 0

for mark in marks:
    if mark >= 50:
        pass_count += 1
    else:
        fail_count += 1

print(f"Total Pass Students: {pass_count}")
print(f"Total Fail Students: {fail_count}")


print("\n--- 3. Simple Data Cleaner ---")
names = [" Alice ", "bob", " CHARLIE "]
# Using list comprehension to strip spaces and convert to lowercase
cleaned_names = [name.strip().lower() for name in names]

print("Cleaned Names:", cleaned_names)


print("\n--- 4. Message Length Analyzer ---")
messages = ["Hi", "Welcome to the platform", "OK"]

for msg in messages:
    msg_length = len(msg)
    if msg_length > 10:
        print(f"Message: '{msg}' | Length: {msg_length} -> [FLAGGED: Exceeds 10 characters]")
    else:
        print(f"Message: '{msg}' | Length: {msg_length}")


print("\n--- 5. Error Message Detector ---")
logs = ["INFO", "ERROR", "WARNING", "ERROR"]
# Using the built-in count() method
error_count = logs.count("ERROR")

print(f"Total ERROR entries detected: {error_count}")
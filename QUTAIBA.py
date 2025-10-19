#قتيبة محمد وهيب كروب B

import hashlib
import requests

def check_password_leak(password):
    
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]

    
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url)

    if response.status_code != 200:
        raise RuntimeError("Error fetching data from API.")

    
    hashes = (line.split(':') for line in response.text.splitlines())
    for h, count in hashes:
        if h == suffix:
            return f" Password found {count} times in leaks!"

    return " Password not found in any known leaks."


password = input("Enter a password to check: ")
result = check_password_leak(password)
print(result)

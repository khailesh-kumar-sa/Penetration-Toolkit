from modules import port_scanner, brute_forcer

def menu():
    print("\nPenetration Testing Toolkit")
    print("[1] Port Scanner")
    print("[2] Brute Forcer")
    print("[0] Exit")
    return input("Choose an option: ")

def main():
    while True:
        choice = menu()
        if choice == "1":
            target = input("Enter target IP or hostname: ").strip()
            try:
                ports = port_scanner.scan_ports(target)
                if ports:
                    print(f"Open ports on {target}: {ports}")
                else:
                    print(f"No open ports detected on {target} in the scanned range.")
            except Exception as e:
                print(f"[ERROR] Port scanning failed: {e}")
        elif choice == "2":
            url = input("Enter login URL: ").strip()
            user_field = input("Enter username field name: ").strip()
            pass_field = input("Enter password field name: ").strip()
            # You can extend these lists or load from a file
            users = ["admin", "user", "test"]
            passwords = ["123456", "password", "admin123"]
            brute_forcer.brute_force_login(url, user_field, pass_field, users, passwords)
        elif choice == "0":
            print("Exiting toolkit...")
            break
        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main()

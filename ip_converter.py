import ipaddress

def ip_to_int(ip_str):    
    try:
        ip = ipaddress.ip_address(ip_str)
        return int(ip)
    except ValueError:
        return None
    
def int_to_ip(num):
    try:
        if 0 <= num <= 0xFFFFFFFF:  
            return str(ipaddress.IPv4Address(num))
        elif 0 <= num <= 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF:
            return str(ipaddress.IPv6Address(num))
        else:
            return None
    except ValueError:
        return None

def main():
    print("=== IPv4/IPv6 ↔ Integer Auto Converter ===")
    user_input = input("Enter an IP address (IPv4/IPv6) or an integer: ").strip()
    if user_input.isdigit():
        num = int(user_input)
        result = int_to_ip(num)
        if result is not None:
            print(f"✅ {num} → {result}")
        else:
            print("❌ Number is out of IPv4/IPv6 range")
    else:
        result = ip_to_int(user_input)
        if result is not None:
            print(f"✅ {user_input} → {result}")
        else:
            print("❌ Invalid IP address")
if __name__ == "__main__":
    main()

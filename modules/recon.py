import os

def run_whois(target):
    output_file = f"reports/whois_{target}.txt"
    print("[*] Running Whois Lookup...")
    command = f"whois {target} > {output_file}"
    os.system(command)
    print(f"[+] Whois data saved to {output_file}")
    return output_file

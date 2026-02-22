import os

def run_nmap(target):
    output_file = f"reports/nmap_{target}.txt"
    print("[*] Running Nmap Scan...")
    command = f"nmap -sV -T4 {target} > {output_file}"
    os.system(command)
    print(f"[+] Nmap scan saved to {output_file}")
    return output_file

import os

def run_nikto(target):
    output_file = f"reports/nikto_{target}.txt"
    print("[*] Running Nikto Web Scan...")
    command = f"nikto -h {target} -nointeractive > {output_file}"
    os.system(command)
    print(f"[+] Nikto results saved to {output_file}")
    return output_file

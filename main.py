from modules.scanner import run_nmap
from modules.recon import run_whois
from modules.webscan import run_nikto
import time
import os

def main():
    target = input("Enter target IP or domain: ")

    if not os.path.exists("reports"):
        os.makedirs("reports")

    start_time = time.time()

    nmap_result = run_nmap(target)
    whois_result = run_whois(target)
    nikto_result = run_nikto(target)

    end_time = time.time()
    execution_time = round(end_time - start_time, 2)

    # Generate final summary report
    with open("reports/final_report.txt", "w") as report:
        report.write("RED TEAM AUTOMATION REPORT\n")
        report.write("===========================\n")
        report.write(f"Target: {target}\n")
        report.write(f"Nmap Report: {nmap_result}\n")
        report.write(f"Whois Report: {whois_result}\n")
        report.write(f"Nikto Report: {nikto_result}\n")
        report.write(f"Execution Time: {execution_time} seconds\n")

    print("\n[+] Scan Complete!")
    print(f"[+] Execution Time: {execution_time} seconds")
    print("[+] Final report generated in reports/final_report.txt")

if __name__ == "__main__":
    main()

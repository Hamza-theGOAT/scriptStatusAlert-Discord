import os
import time
import psutil
import requests
import schedule
from dotenv import load_dotenv
from multiprocessing import Process


def getCredz():
    load_dotenv()
    Khabri = os.getenv("Khabri")
    Scripts = os.getenv("Scripts").split(",")
    return Khabri, Scripts


def scriptCheck(script, url):
    for process in psutil.process_iter(['pid', 'name', 'cmdline']):
        if script in process.info['cmdline']:
            print(f"{script} is running")
            return True
        else:
            print(f"{script} is not running")
            payload = {
                "content": f"Script Down: {script}",
                "embeds": [{
                    "title": f"Script Crashed: {script}",
                    "description": "Mi'Lord, the above script is not operational.\nPray look into the matter.",
                    "color": 16711680
                }]
            }
            response = requests.post(url, json=payload)
            dashedLine = "____________________________________________"
            if response.status_code == 204:
                print(f"Discord Alert Sent\n{dashedLine}")
            else:
                print(
                    f"""Failed to send Alert: {response.status_code}, {response.text}\n{dashedLine}""")
            return False


def main():
    Khabri, Scripts = getCredz()
    for script in Scripts:
        scriptCheck(script, Khabri)


def agnition():
    schedule.every(10).seconds.do(main)
    while True:
        process = Process(target=schedule.run_pending())
        process.start()
        time.sleep(5)


if __name__ == "__main__":
    agnition()

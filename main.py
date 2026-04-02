import logging
import time
import os
from datetime import datetime

os.makedirs('logs', exist_ok=True)

logging.basicConfig(
    filename='logs/app.log',
    filemode='w',
    level=logging.INFO,
    format='%(levelname)s: %(message)s'
)

start_time = time.time()
duration = 60
interval = 5  

while True:
    current_time = time.time()
    elapsed_time = current_time - start_time
    
    if elapsed_time >= duration:
        break

    sys_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    logging.info(f"Working for: {int(elapsed_time)} seconds. Current time: {sys_time}")
    
    time.sleep(interval)

logging.error("Task completed")

import random
import time


# pick random boot id
rand_id = random.randint(0, 99999)
sensor_id = "plant-1"
sequence = 0
age_sec = 0

while True:
    temp_c = round(random.uniform(16.0, 28.0), 1)
    hum_pct = round(random.uniform(35.0, 65.0), 1)
    l_lux = round(random.uniform(200, 500), 1)
    soil = random.randint(1800, 2500)

    print(f"{sensor_id},{rand_id},{sequence},{temp_c},{hum_pct},{l_lux},{soil},{age_sec}", flush=True)

    sequence += 1

    time.sleep(2)
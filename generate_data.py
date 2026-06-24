import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import os

fake = Faker()
random.seed(42)
np.random.seed(42)

OUTPUT_DIR = r"C:\TrafficProject\data"
os.makedirs(OUTPUT_DIR, exist_ok=True)

DISTRICTS = ['Yunusobod','Chilonzor','Shaykhontohur',
             'Mirzo Ulugbek','Sergeli','Yakkasaray','Uchtepa','Bektemir']

STREETS = {
    'Yunusobod':       ["Amir Temur shoh kochasi","Yunusobod kochasi","Navruz kochasi"],
    'Chilonzor':       ["Bunyodkor shoh kochasi","Chilonzor kochasi","Qoratosh kochasi"],
    'Shaykhontohur':   ["Furkat kochasi","Olmazar kochasi","Shota Rustaveli kochasi"],
    'Mirzo Ulugbek':   ["Mirzo Ulugbek kochasi","Ziyolilar kochasi","Bogishamol kochasi"],
    'Sergeli':         ["Sergeli shoh kochasi","Yangi hayot kochasi","Ipak yoli kochasi"],
    'Yakkasaray':      ["Navoi kochasi","Yakkasaray kochasi","Mustakillik kochasi"],
    'Uchtepa':         ["Uchtepa kochasi","Sebzor kochasi","Hamza kochasi"],
    'Bektemir':        ["Bektemir kochasi","Yangi bozor kochasi","Sanoat kochasi"],
}

DISTRICT_COORDS = {
    'Yunusobod':     (41.3275, 69.2890),
    'Chilonzor':     (41.2995, 69.2200),
    'Shaykhontohur': (41.3100, 69.2700),
    'Mirzo Ulugbek': (41.3200, 69.3200),
    'Sergeli':       (41.2400, 69.2600),
    'Yakkasaray':    (41.2900, 69.2500),
    'Uchtepa':       (41.3000, 69.2100),
    'Bektemir':      (41.3450, 69.3500),
}

ACCIDENT_CAUSES   = ['Driver behavior','Speeding','Road condition','Weather','DUI','Signal failure']
CONGESTION_CAUSES = ['Peak hours','Construction','Signal timing','Road blockage','Accident','Event']
VIOLATION_TYPES   = ['Speeding','Red light','DUI','Phone use','Lane violation','Parking violation']
WEATHER_TYPES     = ['Clear','Rain','Fog','Snow','Cloudy']
SEVERITIES        = ['Minor','Major','Fatal']
INFRA_CONDITIONS  = ['Good','Fair','Poor','Critical']
VEHICLE_TYPES     = ['Car','Truck','Bus','Motorcycle','Van']

# 3 yil: 2024, 2025, 2026
YEARS = [2024, 2025, 2026]

print("="*50)
print("  Traffic Data Generator - 2024-2026")
print("="*50)

# 1. REGIONS
print("\n[1/6] regions.csv...")
regions, rid = [], 1
for district, streets in STREETS.items():
    lat_b, lon_b = DISTRICT_COORDS[district]
    for street in streets:
        regions.append({
            'RegionID':   f'REG{rid:03d}',
            'City':       'Toshkent',
            'District':   district,
            'StreetName': street,
            'Latitude':   round(lat_b + random.uniform(-0.01,0.01), 6),
            'Longitude':  round(lon_b + random.uniform(-0.01,0.01), 6),
        })
        rid += 1
df_regions = pd.DataFrame(regions)
df_regions.to_csv(f'{OUTPUT_DIR}\\regions.csv', index=False)
print(f"   OK - {len(df_regions)} qator")

# 2. ACCIDENTS - 3 yil uchun
print("\n[2/6] accidents.csv...")
accidents = []
acc_id = 1
for year in YEARS:
    # Har yil uchun hodisalar soni (yildan yilga kamayib borsin)
    count = 1000 if year == 2024 else 870 if year == 2025 else 740
    for i in range(count):
        district = random.choice(DISTRICTS)
        street   = random.choice(STREETS[district])
        severity = random.choices(SEVERITIES, weights=[50,35,15])[0]
        
        # Yil boshidan oxirigacha tasodifiy sana
        start = datetime(year, 1, 1)
        end   = datetime(year, 12, 31) if year < 2026 else datetime(2026, 6, 15)
        delta = (end - start).days
        dt = start + timedelta(
            days=random.randint(0, delta),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59))
        
        month = dt.month
        if month in [12,1,2]:
            weather = random.choices(WEATHER_TYPES, weights=[30,20,15,25,10])[0]
        elif month in [3,4,10,11]:
            weather = random.choices(WEATHER_TYPES, weights=[40,30,15,5,10])[0]
        else:
            weather = random.choices(WEATHER_TYPES, weights=[60,20,10,1,9])[0]

        injuries   = 0 if severity=='Minor' else random.randint(1,5) if severity=='Major' else random.randint(0,4)
        fatalities = random.randint(1,3) if severity=='Fatal' else 0

        accidents.append({
            'AccidentID': f'ACC{acc_id:04d}',
            'Year':       year,
            'DateTime':   dt.strftime('%Y-%m-%d %H:%M:%S'),
            'District':   district,
            'StreetName': street,
            'Cause':      random.choice(ACCIDENT_CAUSES),
            'Severity':   severity,
            'Weather':    weather,
            'Injuries':   injuries,
            'Fatalities': fatalities,
        })
        acc_id += 1

df_accidents = pd.DataFrame(accidents)
df_accidents.to_csv(f'{OUTPUT_DIR}\\accidents.csv', index=False)
print(f"   OK - {len(df_accidents)} qator")
print(f"   2024: {(df_accidents.Year==2024).sum()} | 2025: {(df_accidents.Year==2025).sum()} | 2026: {(df_accidents.Year==2026).sum()}")

# 3. CONGESTION - 3 yil uchun
print("\n[3/6] congestion.csv...")
congestion = []
con_id = 1
for year in YEARS:
    count = 1500 if year == 2024 else 1300 if year == 2025 else 1100
    for i in range(count):
        district = random.choice(DISTRICTS)
        street   = random.choice(STREETS[district])
        start = datetime(year, 1, 1)
        end   = datetime(year, 12, 31) if year < 2026 else datetime(2026, 6, 15)
        delta = (end - start).days
        dt = start + timedelta(days=random.randint(0,delta), hours=random.randint(0,23), minutes=random.randint(0,59))
        hour = dt.hour
        if hour in [7,8,9,16,17,18,19]:
            speed, duration = random.randint(8,25), random.randint(25,90)
        elif hour in [0,1,2,3,4,5]:
            speed, duration = random.randint(50,70), random.randint(0,10)
        else:
            speed, duration = random.randint(25,50), random.randint(5,35)
        vehicle_count = random.randint(50,800)
        congestion.append({
            'CongestionID':     f'CON{con_id:04d}',
            'Year':             year,
            'DateTime':         dt.strftime('%Y-%m-%d %H:%M:%S'),
            'District':         district,
            'StreetName':       street,
            'Speed_kmh':        speed,
            'Duration_min':     duration,
            'VehicleCount':     vehicle_count,
            'Cause':            random.choice(CONGESTION_CAUSES),
            'CapacityUtil_pct': round(min(vehicle_count/1000*100,100),1),
        })
        con_id += 1

df_cong = pd.DataFrame(congestion)
df_cong.to_csv(f'{OUTPUT_DIR}\\congestion.csv', index=False)
print(f"   OK - {len(df_cong)} qator")

# 4. VIOLATIONS
print("\n[4/6] violations.csv...")
violations = []
penalty_map = {'Speeding':700000,'Red light':500000,'DUI':2000000,'Phone use':250000,'Lane violation':300000,'Parking violation':150000}
for i, row in df_accidents.iterrows():
    if random.random() < 0.70:
        vtype = random.choice(VIOLATION_TYPES)
        violations.append({
            'ViolationID':   f'VIO{i+1:04d}',
            'AccidentID':    row['AccidentID'],
            'Year':          row['Year'],
            'Type':          vtype,
            'PenaltyAmount': random.randint(int(penalty_map[vtype]*0.5), int(penalty_map[vtype]*1.5)),
            'VehicleType':   random.choice(VEHICLE_TYPES),
            'DateTime':      row['DateTime'],
        })
df_viol = pd.DataFrame(violations)
df_viol.to_csv(f'{OUTPUT_DIR}\\violations.csv', index=False)
print(f"   OK - {len(df_viol)} qator")

# 5. WEATHER
print("\n[5/6] weather.csv...")
weather_data = []
for i in range(1200):
    district = random.choice(DISTRICTS)
    year = random.choice(YEARS)
    start = datetime(year, 1, 1)
    end   = datetime(year, 12, 31) if year < 2026 else datetime(2026, 6, 15)
    delta = (end - start).days
    dt = start + timedelta(days=random.randint(0,delta), hours=random.randint(0,23))
    month = dt.month
    wtype = random.choice(WEATHER_TYPES)
    vis_map = {'Clear':random.randint(8000,10000),'Cloudy':random.randint(5000,8000),'Rain':random.randint(2000,5000),'Fog':random.randint(100,1000),'Snow':random.randint(500,2000)}
    temp = random.randint(-8,5) if month in [12,1,2] else random.randint(5,20) if month in [3,4,10,11] else random.randint(20,38)
    weather_data.append({
        'WeatherID':     f'WEA{i+1:04d}',
        'Year':          year,
        'DateTime':      dt.strftime('%Y-%m-%d %H:%M:%S'),
        'District':      district,
        'WeatherType':   wtype,
        'Visibility_m':  vis_map.get(wtype,5000),
        'Temperature_C': temp,
        'Humidity_pct':  random.randint(30,95),
    })
df_weather = pd.DataFrame(weather_data)
df_weather.to_csv(f'{OUTPUT_DIR}\\weather.csv', index=False)
print(f"   OK - {len(df_weather)} qator")

# 6. INFRASTRUCTURE
print("\n[6/6] infrastructure.csv...")
infra = []
impr_map = {
    'Good':     'No action needed',
    'Fair':     random.choice(['Pothole repair','Line repainting','Sign replacement']),
    'Poor':     random.choice(['Road resurfacing','Lighting upgrade','Drainage fix']),
    'Critical': random.choice(['Full reconstruction','Emergency repair','Lane closure']),
}
for idx, row in df_regions.iterrows():
    cond = random.choices(INFRA_CONDITIONS, weights=[30,35,25,10])[0]
    infra.append({
        'InfrastructureID':  f'INF{idx+1:03d}',
        'RegionID':          row['RegionID'],
        'District':          row['District'],
        'StreetName':        row['StreetName'],
        'Condition':         cond,
        'ImprovementNeeded': impr_map[cond],
        'LastInspected':     fake.date_between(start_date='-2y',end_date='today').strftime('%Y-%m-%d'),
        'EstimatedCost_USD': 0 if cond=='Good' else random.randint(5000,500000),
    })
df_infra = pd.DataFrame(infra)
df_infra.to_csv(f'{OUTPUT_DIR}\\infrastructure.csv', index=False)
print(f"   OK - {len(df_infra)} qator")

print("\n" + "="*50)
print("  TAYYOR! 2024-2026 yillar uchun data!")
print("="*50)
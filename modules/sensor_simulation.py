
import pandas as pd
import random
from datetime import datetime

def generate_dustbin_data():

    dustbins = [
        {"Bin_ID": "BIN001", "Location": "Banashankari", "Latitude": 12.9250, "Longitude": 77.5460},
        {"Bin_ID": "BIN002", "Location": "Jayanagar", "Latitude": 12.9250, "Longitude": 77.5838},
        {"Bin_ID": "BIN003", "Location": "JP Nagar", "Latitude": 12.9077, "Longitude": 77.5850},
        {"Bin_ID": "BIN004", "Location": "BTM Layout", "Latitude": 12.9166, "Longitude": 77.6101},
        {"Bin_ID": "BIN005", "Location": "Basavanagudi", "Latitude": 12.9420, "Longitude": 77.5680},
        {"Bin_ID": "BIN006", "Location": "Vijayanagar", "Latitude": 12.9719, "Longitude": 77.5300},
        {"Bin_ID": "BIN007", "Location": "Malleshwaram", "Latitude": 13.0031, "Longitude": 77.5643},
        {"Bin_ID": "BIN008", "Location": "Rajajinagar", "Latitude": 12.9910, "Longitude": 77.5530},
        {"Bin_ID": "BIN009", "Location": "Koramangala", "Latitude": 12.9352, "Longitude": 77.6245},
        {"Bin_ID": "BIN010", "Location": "Indiranagar", "Latitude": 12.9784, "Longitude": 77.6408}
    ]

    for bin_data in dustbins:
        bin_data["Fill_Level"] = random.choice([
    25, 45, 55, 65, 78,
    82, 88, 92, 95, 40
])
        bin_data["Capacity_Litres"] = 100
        bin_data["Last_Updated"] = datetime.now().strftime("%H:%M:%S")

        if bin_data["Fill_Level"] >= 80:
            bin_data["Status"] = "Collection Required"
        elif bin_data["Fill_Level"] >= 50:
            bin_data["Status"] = "Nearly Full"
        else:
            bin_data["Status"] = "Normal"

    return pd.DataFrame(dustbins)

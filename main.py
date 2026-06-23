# Project 15: Neuro-Transport Logic
# Estimating arrival times based on simple logic

def main():
    print("--- Neuro-Transport Logic v1.0 ---")
    distance = float(input("Distance to destination (km): "))
    speed = 40 # Average speed of a bus in rural areas (km/h)
    
    time_hours = distance / speed
    time_minutes = time_hours * 60
    
    print(f"\nExpected Travel Time: {time_minutes:.0f} minutes.")
    print("Tip: Add 10 minutes for social stops and rural road conditions.")
# Weather Monitoring System

# 1. Collect Sensor Data
temperature = float(input("Enter temperature from sensor: "))

print("Sensor Data Collected:", temperature, "°C")

# 2. Detect Abnormal Conditions
if temperature > 40:
    condition = "High Temperature"

elif temperature < 10:
    condition = "Low Temperature"

else:
    condition = "Normal"

print("Weather Condition:", condition)

# 3. Generate Alert Immediately
if condition != "Normal":
    print("ALERT! Abnormal weather condition detected!")
    print("Condition:", condition)

else:
    print("Weather condition is normal. No alert required.")
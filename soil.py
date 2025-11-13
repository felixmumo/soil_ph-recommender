"""""
The Agriculture Research Department needs a Python program that helps farmers get advice based on soil pH levels. Requirements:
a) The program should prompt the user to enter the soil pH value (a number between 0 and 14).
b) The program should then provide advice according to the pH range below:
Soil pH	Soil Type	AI Advice
Below 5.5	Acidic	Add agricultural lime; suitable for crops like potatoes and pineapples.
5.6 – 7.5	Neutral	Ideal for most crops such as maize, beans, and vegetables.
Above 7.5	Alkaline	Add organic matter or sulfur; suitable for barley and cabbage.
c) The program should display the Soil pH, Soil Type, and AI Advice clearly on the screen.
d) Include validation to ensure the entered value is between 0 and 14.
"""""# soil.py
# Soil pH advice script
print("Welcome to the Soil pH Advisory Service")
#enter soil pH value
soil_ph = float(input("Please enter the soil pH value (0-14): "))
# Input validation for soil pH value
while soil_ph < 0 or soil_ph > 14:
    print("Invalid pH value entered. Please enter a value between 0 and 14.")
    soil_ph = float(input("Please enter the soil pH value (0-14): "))
# Provide advice based on soil pH value
if soil_ph < 5.5:
    soil_type = "Acidic"
    advice = "Add agricultural lime; suitable for crops like potatoes and pineapples."
elif 5.6 <= soil_ph <= 7.5:
    soil_type = "Neutral"
    advice = "Ideal for most crops such as maize, beans, and vegetables."
else:
    soil_type = "Alkaline"
    advice = "Add organic matter or sulfur; suitable for barley and cabbage."
# Display the results
print(f"Soil pH: {soil_ph}")
print(f"Soil Type: {soil_type}")
print(f"AI Advice: {advice}")

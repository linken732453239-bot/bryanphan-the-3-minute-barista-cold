import random

LINES = [
    "30g coarse-ground coffee, 250ml cold water. Steep 12 hours in the fridge. Strain through a filter. Concentrate is ready.",
    "Use 1:8 coffee to water. Cold brew overnight. Morning concentrate.",
    "30g coffee, 240ml cold water. 12 hours in fridge. Strain. Dilute 1:1 with milk.",
    "Grind 35g coarse. Add 300ml cold water. Refrigerate 12 hours. Filter into a jar.",
    "Cold brew: 1 part coffee, 8 parts cold water. Steep 12 hours. Strain. Serve over ice.",
    "25g coffee, 200ml cold water. 12 hours in the fridge. Strain. Add water to taste.",
    "Use a French press. 30g coarse coffee, 250ml cold water. Plunge after 12 hours.",
    "Cold brew concentrate: 40g coffee, 300ml water. 12 hours. Strain. Dilute 1:3.",
    "One cup coarse-ground coffee, four cups cold water. Overnight. Strain. Keep in fridge.",
    "32g coffee, 256ml cold water. 12 hours. Strain through a paper filter. Done.",
]

if __name__ == "__main__":
    print(random.choice(LINES))

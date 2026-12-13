import os

LINE = (
    "Stunning graphics and great snacks, but my back forecasts rain, "
    "my knees file noise complaints on stairs, and sleep is sold "
    "separately: two stars."
)

assert 1 <= len(LINE) <= 180 and len(LINE.split()) <= 25
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)

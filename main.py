import os

LINE = (
    "You left Friday's grounds marinating in me for 61 hours, "
    "so Monday's coffee drips out one drop per hour."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

def convert_to_km(miles):
    if miles < 0:
        return False
    milla = 1.60934

    return f"{round(miles * milla, 2)}"

print(convert_to_km(21))
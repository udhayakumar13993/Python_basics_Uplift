# Write code that:
# 1. Opens a file "temperatures.txt" which contains one temperature per line.
# 2. Reads all lines using readlines().
# 3. Converts them to floats.
# 4. Uses a function `average_temp(data)` to compute the average.
# 5. Prints:
# - The average temperature
# - "High" if avg > 25
# - "Moderate" if 15 <= avg <= 25
# - "Low" if avg < 15


def get_temp_list():
    with open("temp.txt", "r") as file:
        lines = file.readlines()
    float_list =[]
    for i in lines:
        float_list.append(float(i.strip()))
    return float_list


def average_temp(float_list):
    avg_val = sum(float_list)/len(float_list)
    if avg_val>25:
        return "High"
    elif 15 <= avg_val <= 25:
        return "Moderate"
    elif avg_val<=15:
        return "Low"
    
temp_val = get_temp_list()
print(average_temp(temp_val))


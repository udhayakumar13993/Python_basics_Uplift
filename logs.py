# Write a program that:
# 1. Opens a file "logs.txt" and reads each line.
# 2. Each line is formatted like: "LEVEL: message"
# 3. Use a function `count_level(filename, level)` that:
# - Opens the file
# - Counts how many lines start with the given level (e.g., "ERROR")
# - Uses loops + if to check matching lines
# 4. Print how many ERROR, WARNING, and INFO lines are in the file.

# Function to count lines by log level
def count_level(filename, level):
    count = 0
    
    with open(filename, 'r') as file:
        for line in file:
            # Remove extra spaces/newlines
            line = line.strip()
            
            # Check if line starts with the given level
            if line.startswith(level + ":"):
                count += 1
    
    return count


# Main execution
filename = "logs.txt"

error_count = count_level(filename, "ERROR")
warning_count = count_level(filename, "WARNING")
info_count = count_level(filename, "INFO")

print("ERROR lines:", error_count)
print("WARNING lines:", warning_count)
print("INFO lines:", info_count)

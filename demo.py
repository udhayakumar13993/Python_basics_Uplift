def count_long_lines(filename, limit):
    count = 0
    with open(filename, 'r') as file:
        for line in file:              # for-loop
            if len(line.strip()) > limit:   # if-statement
                count += 1
    return count


# Main program
filename = input("Enter filename: ")
limit = int(input("Enter length limit: "))

result = count_long_lines(filename, limit)

print("Number of lines longer than", limit, ":", result)
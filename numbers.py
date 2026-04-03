def write_numbers(file_name):
    with open(file_name, "w") as file:
        while True:   # while-loop
            user_input = input("Enter an integer (or type 'stop' to finish): ")
            
            if user_input.lower() == "stop":   # stop condition
                break
            
            try:
                num = int(user_input)   # validate integer
                file.write(str(num) + "\n")   # write to file
            except ValueError:
                print("Invalid input, please enter a valid integer.")

# Call the function
write_numbers("numbers.txt")



def read_file(file_name):
    sum_of_elements =0
    with open(file_name,"r") as file:
        for line in file:
            line = line.strip()
            try:
                num = int(line)   # try converting to integer
                sum_of_elements += num
            except ValueError:
                # skip non-numeric lines
                continue
    return sum_of_elements

Sum_of_elements = read_file("numbers.txt")
print(f'sum of elements {Sum_of_elements}')

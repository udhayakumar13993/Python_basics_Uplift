# Create a function `filter_words(input_file, output_file, min_length)` that:
# 1. Opens input_file, reads all lines.
# 2. For each line, splits into words.
# 3. Uses a loop + if-statement to keep only words whose length >= min_length.
# 4. Writes these filtered words into output_file (one line per original line).
# Then call the function using any sample input/output filenames.


def filter_words(inp_file,op_file,min_len):
    
    # read the inp_file
    with open(inp_file, "r") as infile, open(op_file, "w") as outfile:
        for line in infile:
            new_arr = line.split()
            filter_words = []
            for i in new_arr:
                if len(i)>=min_len:
                    filter_words.append(i)
            outfile.write(" ".join(filter_words)+"\n")
            

filter_words("demo.txt","words.txt",5)
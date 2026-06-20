from itertools import groupby

input_file = "RF01852.fa"
output_file = "first300.fasta"
max_sequences = 300

count = 0
with open(input_file) as f, open(output_file, "w") as out:
    for is_header, group in groupby(f, lambda line: line.startswith(">")):
        if is_header:
            if count >= max_sequences:
                break
            count += 1
        for line in group:
            out.write(line)

import ast

valid = 0
invalid = 0
total = 0

with open("rpni_dataset.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        try:
            sequence, response = ast.literal_eval(line)
            total += 1

            # OFF and UNK are considered invalid sequences
            if response in ("OFF", "UNK"):
                invalid += 1
                continue

            # Convert FTP response code to integer
            code = int(response)

            # Valid protocol progression: 1xx, 2xx, 3xx
            if 100 <= code < 400:
                valid += 1
            else:
                invalid += 1

        except Exception as e:
            print(f"Skipping malformed line:\n{line}\nError: {e}")

print("=" * 40)
print(f"Total sequences   : {total}")
print(f"Valid sequences   : {valid}")
print(f"Invalid sequences : {invalid}")
print("=" * 40)

print(f"Valid %   : {valid / total * 100:.2f}%")
print(f"Invalid % : {invalid / total * 100:.2f}%")
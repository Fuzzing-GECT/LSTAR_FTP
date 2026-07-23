import ast
from aalpy.learning_algs import run_RPNI

# ============================================================
# Read RPNI dataset from text file
# ============================================================

data = []

with open("rpni_dataset.txt", "r") as f:
    for line in f:
        line = line.strip()
        if line:
            data.append(ast.literal_eval(line))

print("Dataset size:", len(data))
print("First 20 samples:")
for sample in data[:20]:
    print(sample)

print("Unique samples:", len(set(data)))

outputs = {output for _, output in data}
print("Outputs:", outputs)

# ============================================================
# Run RPNI
# ============================================================

rpni_model = run_RPNI(
    data=data,
    automaton_type='mealy',
    print_info=True
)

print("\nLearning Finished")
print("States:", len(rpni_model.states))

# Save model
rpni_model.save("vsftpd_rpni")

# Visualize
rpni_model.visualize(
    path="ftp_rpni_model",
    file_type="pdf"
)
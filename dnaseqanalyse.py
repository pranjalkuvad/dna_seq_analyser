
# DNA Sequence Analyser

dna = "ATGCGATCGATCGTAGCTAG"

# 1. Calculate sequence length
length = len(dna)

# 2. Count nucleotides
count_A = dna.count("A")
count_T = dna.count("T")
count_G = dna.count("G")
count_C = dna.count("C")

# 3. Calculate GC content
gc_content = ((count_G + count_C) / length) * 100

# Display results
print("DNA Sequence:", dna)
print("Sequence Length:", length)

print("A:", count_A)
print("T:", count_T)
print("G:", count_G)
print("C:", count_C)

print("GC Content:", round(gc_content, 2), "%")

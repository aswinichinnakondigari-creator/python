quote = "PRACTICE MAKES MAN PERFECT"

# Basic slices
print(quote[0:8])      # PRACTICE
print(quote[9:14])     # MAKES
print(quote[15:18])    # MAN
print(quote[19:26])    # PERFECT

# Reverse slices
print(quote[25:18:-1]) # TCEFREP
print(quote[13:8:-1])  # SEKAM

# Creative slices
print(quote[0:26:2])   # PATC AE A EFC
print(quote[25:0:-2])  # TERPNMSKMEICR
print(quote[::-3])     # CFE A EA CTAP


# 1. Positive and Negative Indexing
Institute = "Besant TECHNOLOGIES"

# Print the character “T”
print(Institute[7])    # Positive indexing → T
print(Institute[-11])  # Negative indexing → T

# Print the character “G”
print(Institute[15])   # Positive indexing → G
print(Institute[-3])   # Negative indexing → G

# Print the character “H”
print(Institute[8])    # Positive indexing → H
print(Institute[-10])  # Negative indexing → H

# Print the character “S”
print(Institute[0])    # Positive indexing → S (from "Besant")
print(Institute[-1])   # Negative indexing → S (last character)

# 2. Slicing Exercise
stmt = "I AM LEARNING PYTHON AT Besant TECHNOLOGIES"

# Find the length
print(len(stmt))  # Output: 42

# Print each word using forward slicing
print(stmt[0:1])    # I
print(stmt[2:4])    # AM
print(stmt[5:13])   # LEARNING
print(stmt[14:20])  # PYTHON
print(stmt[21:23])  # AT
print(stmt[24:30])  # Besant
print(stmt[31:42])  # TECHNOLOGIES

# Print each word using backward (negative) slicing
print(stmt[-42:-41])   # I
print(stmt[-40:-38])   # AM
print(stmt[-37:-29])   # LEARNING
print(stmt[-28:-22])   # PYTHON
print(stmt[-21:-19])   # AT
print(stmt[-18:-12])   # Besant
print(stmt[-11:])      # TECHNOLOGIES
barcodes = []

colors = ['r', 'o', 'y', 'g', 'b', 'v']

# Read all ids, convert to int
with open("4.txt") as fid:
  current = fid.readline()
  while current != '':
    current = current.strip()
    barcodes.append(current)
    next = fid.readline()
    current = next

barcode = ''.join(barcodes)
print(barcode)

# Find instruction
instructions = []

# for barcode in barcodes:
for chunk in range(1, len(barcode)+1):
  # chunk += 1
  seq = ["?" for _ in range(chunk)]

  for i in range(len(barcode)):
    c = barcode[i]
    chunked_i = i % chunk
    if c != '?':
      seq[chunked_i] = c

  matched = True
  for i in range(len(barcode)):
    chunked_i = i % chunk
    if barcode[i] != "?" and barcode[i] != seq[chunked_i]:
      matched = False

  if matched:
    print(seq)
    instructions.append(len(seq))
    break

print("Instructions: ", sum(instructions))

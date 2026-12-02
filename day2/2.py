from itertools import cycle

program = []
pattern = ['r', 'o', 'y', 'g', 'b', 'v']
cycled_pattern = cycle(pattern)

# Read program
with open("2.txt") as fid:
  current = fid.readline().strip()
  for color in current:
    if color != '':
      program.append(color)

# Rearrange program
# sort by pattern
counter = {}
for p in program:
  if p not in counter:
    counter[p] = 1
  else:
    counter[p] += 1

new_program = []

candidate = 0
current = pattern[0]  # robot starts on red
for _ in range(len(program)):
  i = pattern.index(current)
  for back in range(len(pattern)):
    candidate = pattern[(i - back) % len(pattern)]
    if counter.get(candidate, 0) > 0:
      break

  new_program.append(candidate)
  counter[candidate] -= 1
  current = candidate

# Find jumps counts the first item as 0 steps, so put the starting red in front
new_program.insert(0, pattern[0])

# assign new program
program = new_program

# Find jumps
total_steps = []
always_start_with = pattern[0]
for i, current_p in enumerate(program):
  if i == 0:
    steps = 0
  else:
    steps = 1
  for p in cycled_pattern:
    if current_p == p:
      total_steps.append(steps)
      print(f"Found! ({current_p}) Distance: {steps}")
      break
    steps += 1
  steps = 0

print("Total steps:", sum(total_steps))

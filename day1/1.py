nums = []

# Read all ids, convert to int
with open("1.txt") as fid:
  current = fid.readline()
  while current != '':
    # conver to int
    current = current.strip()
    try:
      current_int = int(current)
      print(current_int)
      nums.append(current_int)
    except Exception as error:
      print(f"String {current} can't be converted to int: {error}")

    next = fid.readline()
    current = next

# Count common
counter = {}
for num in nums:
  if num not in counter:
    counter[num] = 1
  else:
    counter[num] += 1

# Find 3 most common
most_n_common = 3 # 3 most common
most_common = []

current = most_n_common
while current != 0:
  # find the biggest that is not in common yet
  max_id = -1
  max_freq = 0
  for current_id, freq in counter.items():
    if current_id in most_common:
      continue

    if freq >= max_freq:
      max_freq = freq
      max_id = current_id

  most_common.append(max_id)

  current -= 1

print("Found most common", most_common)

# Find 3 most common
least_n_common = 3 # 3 most common
least_common = []

current = least_n_common
while current != 0:
  # find the smallest that is not in common yet
  min_id = -1
  min_freq = 100000000
  for current_id, freq in counter.items():
    if current_id in least_common:
      continue

    if freq <= min_freq:
      min_freq = freq
      min_id = current_id

  least_common.append(min_id)

  current -= 1

print("Found least common", least_common)

# Multiple IDs for most common
total_most_common = 1
for n in most_common:
  total_most_common *= n
print("Total most common:", total_most_common)

# Multiple IDs for least common
total_least_common = 1
for n in least_common:
  total_least_common *= n
print("Total least common:", total_least_common)

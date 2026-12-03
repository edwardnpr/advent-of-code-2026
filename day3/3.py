mapp = []

# Read program
with open("3.txt") as fid:
  lines = fid.readlines()
  for l in lines:
    current = l.strip()
    # skip empty lines
    if current == "":
      continue
    line = []
    for bit in current:
      line.append(bit)
    mapp.append(line)

h = len(mapp)
w = len(mapp[0])

# Find squares
squares = 0

for i in range(h):
  for j in range(w):
    # find anchor top left corner
    if mapp[i][j] != '#':
      continue

    # incr size on iter
    size = 1

    # ensure shifts are within
    while i + size < h and j + size < w:
      # top right - same row, but to right
      top_right = mapp[i][j + size]
      # bottom left - same column, but lower
      bottom_left = mapp[i+size][j]
      # bottom right - go right and down
      bottom_right = mapp[i+size][j+size]
      # if all #, square
      if top_right == '#' and bottom_left == '#' and bottom_right == '#':
        squares += 1
      # increase size of square
      size += 1

# Find shifted squares
shifted = 0

for i in range(h):
  for j in range(w):
    # find the top corner
    if mapp[i][j] != '#':
      continue

    # go right and down
    # from 1 - to skipe part 1
    for r in range(1, w):
      for d in range(1, h):
        # find corner 2
        # turn, go down by d, and right by r
        i2 = i + d
        j2 = j + r
        # find corner 3
        # turn, go down by r, and left by d
        i3 = i2 + r
        j3 = j2 - d
        # find corner 4
        # turn, go up by d, and left by r
        i4 = i3 - d
        j4 = j3 - r

        # skiping if overflowing
        # if corener 2 is below bottom or too far right
        if i2 >= h or j2 >= w:
          continue
        # if corner 3 is below bottom, or far left or right
        if i3 >= h or j3 < 0 or j3 >= w:
          continue
        # if corner 4 is below bottom, or far left
        if i4 >= h or j4 < 0:
          continue

        # check if all # - nice
        if mapp[i2][j2] == '#' and mapp[i3][j3] == '#' and mapp[i4][j4] == '#':
          shifted += 1

print("original ", squares)
print("+ shifted", shifted)
print(squares + shifted)

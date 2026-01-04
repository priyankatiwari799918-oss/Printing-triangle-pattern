rows = 6
for i in range(rows):
    #for spaces
    for j in range(rows - i- 1):
        print(" ",end = " ")
    """
    # For space calculation
    1st time = 6-0-1
    2st time = 6-1-1
    3st time = 6-2-1
    4st time = 6-3-1
    5st time = 6-4-1
    6st time = 6-5-1
      """
    for j in range(2*i+1):
        print("o", end = " ")
    print()
    """
    # For star calculation
    1st time = 2*0+1
    2st time = 2*1+1
    3st time = 2*2+1
    4st time = 2*3+1
    5st time = 2*4+1
    6st time = 2*5+1"""
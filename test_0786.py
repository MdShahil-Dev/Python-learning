RESET = "\033[0m"
for i in range(6):
    for j in range(7):
        if ((i == 0 and j % 3 != 0) or
            (i == 1 and j % 3 == 0) or
            (i - j == 2) or
            (i + j == 8)):
            print(f"{RESET}*", end=" ")
        else:
            print(" ", end=" ")
    print()


# ##(q2)Red Heart Pattern in Python

# RED = "\033[91m"

# for i in range(6):
#     for j in range(7):
#         if ((i == 0 and j % 3 != 0) or
#             (i == 1 and j % 3 == 0) or
#             (i - j == 2) or
#             (i + j == 8)):
#             print(f"{RED}*{RESET}", end=" ")
#         else:
#             print(" ", end=" ")
#     print()
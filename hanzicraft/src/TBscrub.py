import char_decomp

count_skipped = 0
count_recorded = 0

# for char in char_decomp.MK_CHARS:
#     try:
#         char_decomp.findTL(char)
#         count_recorded += 1
#     except Exception:
#         print(char)
#         count_skipped += 1

# print("TL skipped: " + str(count_skipped))
# print("TL recorded: " + str(count_recorded))

# count_skipped = 0
# count_recorded = 0

# for char in char_decomp.MK_CHARS:
#     try:
#         char_decomp.findBR(char)
#         count_recorded += 1
#     except Exception:
#         #print(char)
#         count_skipped += 1

# print("BR skipped: " + str(count_skipped))
# print("BR recorded: " + str(count_recorded))


"""
唭
斝
囓
喫
踰
˥
氎
跼
囅
L
"""

print(char_decomp.findTL('斝'))

import char_decomp

# count_skipped = 0
# count_recorded = 0

# for char in char_decomp.MK_CHARS:
#     try:
#         char_decomp.findTL(char)
#         count_recorded += 1
#     except Exception:
#         print(char)
#         count_skipped += 1

# print("skipped: " + str(count_skipped))
# print("recorded: " + str(count_recorded))

"""
鄙
雖
逞
唭
鵑
部
鄂
鶚
斝
獸
"""

print(char_decomp.findTL("鄙"))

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
唭 # Too rare 
鄂
鶚
斝
獸
囓
戢
顎
喫
踰
˥
氎
跼
囅
L
劋
嚚
懸
"""

print(char_decomp.findTL('鄂'))

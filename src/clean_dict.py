PATH = '../files/mk_dict.txt'

with open(PATH, 'r') as file:
    data = file.read()
    print("".join(data.split()))
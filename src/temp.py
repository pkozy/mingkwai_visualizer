with open("temp", "r") as file:
    data = file.read()
    data = data.replace("\n", "")

    clean_data = ""
    for char in data:
        if char not in clean_data:
            clean_data += char

    print(clean_data)

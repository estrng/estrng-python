def calculate_love_score(name1: str, name2: str):
    true = "TRUE"
    love = "LOVE"
    true_count, love_count = 0, 0
    name1 = name1.upper()
    name2 = name2.upper()

    for letter in true:
        if letter in name1:
            true_count += name1.count(letter)
        if letter in name2:
            true_count += name2.count(letter)

    for letter in love:
        if letter in name1:
            love_count += name1.count(letter)
        if letter in name2:
            love_count += name2.count(letter)

    love_score = int(str(true_count) + str(love_count))
    print(love_score)


calculate_love_score("Anna", "Jhow")

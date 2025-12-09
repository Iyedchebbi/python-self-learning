def find_max(list_numbers):
    maxi= list_numbers[0]
    for number in list_numbers:
        if number>maxi:
            maxi= number
    return maxi


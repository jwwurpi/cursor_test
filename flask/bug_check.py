def get_even_average(numbers):
    total = 0
    count = 0
    for num in numbers:
        if num % 2 == 0:
            total = total + num
            count = count + 1
        else:
            continue
    if count == 0:
        return 0
    return total / count

def main():
    data = [1, 2, 3, 4, 5, 6, 7, 8]
    average = get_even_average(data)
    print("The average is: " + str(average))

main()
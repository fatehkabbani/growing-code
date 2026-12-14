def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def count_days(day):
        if day > days:
            print("Harvest Time!")
            return
        else:
            print(f"day {day}")
            count_days(day + 1)
    count_days(1)

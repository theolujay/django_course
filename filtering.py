# new_list = 10,15,16,19.22
# original_list = 1,2,3,4,5,6,7,

# both = new_list + original_list

# print(both)

list_of_integers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

new_list = []

for num in list_of_integers:
    if num % 2 == 0:
        new_list.append(num)
print(list_of_integers)
print(new_list)
def string_func(s):
    length = len(s)
    lst = []
    for i in range(length):
        for j in range(i, length):
            if s[i] == s[j]:
                lst.append(s[i : j + 1])
    items = len(lst)
    print('The number of contiguous string     with same 1st and last letter===', items)
    print('The Contiguous strings with same start and end letter are as follows==')
    return lst

string1 = input('enter the string: ')
result = string_func(string1)
print(result)
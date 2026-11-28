# import json

# value = 'Python is the is the programming language'

# words = value.split()
# dubli = []
# result = {}

# for i in words:
#     if i not in dubli:
#         coun = 0

#         for j in words:
#             if i == j:
#                 coun += 1

#         dubli.append(i)
#         result[i] = coun

# print(json.dumps(result, indent=4))


values = ['Python', 'Java', 'Apple', 'Django', 'C++']

for i in range(len(values)):
    for j in range(i+1, len(values)):
        if values[i]>values[j]:
            emp=values[i]
            values[i]=values[j]
            values[j]=emp
print(values)


    

    
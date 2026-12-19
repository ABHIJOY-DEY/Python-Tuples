pet_count = int(input())
pet_list = []

for i in range(pet_count):
    name = input()
    age = int(input())
    pet_info = (name , age)
    pet_list.append(pet_info)

search_index = int(input())
selected_pet = pet_list[search_index]
print("Pet found:", selected_pet[0])

young_pets = []
for pet in pet_list:
    if pet[1] < 3:
        young_pets.append(pet)
print("Young pets:", len(young_pets))

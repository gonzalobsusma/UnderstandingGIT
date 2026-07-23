 # a = 42
 # b = 3.14
 # c = "hello AI"
 # d =[1,2,3]
 # e = {"x" : 10}
 # f = True
 # g = None

# print(type(a))

# score_text = "85"
# score_number = int(score_text)
# print(score_number + 10)

# a = 10
# b = 3

# print( a + b)
# print( a - b)
# print( a * b)
# print( a / b)
# print( a // b)
# print( a % b)
# print( a ** b)

# x = 18 
# y = 20

# print(x == y)
# print( x < y and x > 10)
# print(not(x == y))

# grade = 78

# if grade >=90:
#     print("Exellent")
# elif grade >= 75:
#     print("Passed")
# else:
#     print("Needs Improvement")

# weather = "rainy"
# has_umbrella = False

# if weather == "rainy":
#     if has_umbrella:
#         print("you're covered")
#     else:
#         print("you might get wet")
    
# else:
#     print("Enjoy the Sunshine")

# fruits = ["apple", "banana", "mango"]

# for fruit in fruits:
#     print("I like", fruit)




# for i in range (1, 7):
#     print("Count", i)

# attemps = 0

# while attempts < 3:
#     print("attempt number", attempts + 1)
#     attempts +=1

# score = [88, 92, 79, 95]

# print(score[0])
# print(score[-1])
# score.append(100)
# print(len(score))
# print(sum(score) / len(score))

# for scores in score:
#     if scores >=90:
#         print(scores, "is a high score")
# print(score)

# student = {
#     "name" : "Ana",
#     "age" : 21,
#     "grades" : [88, 92, 100]


# }

# print(student["name"])
# print(student["grades"][1])
# student["age"] = 22
# student["year-level"] = 3

# for key, value in student.items():
#     print(key,":" ,value)



# def calculate_average(number):
#     total = sum(number)
#     count = len(number)
#     return total // count
# result = calculate_average([80, 90, 100])
# print(result)

# def classify_bmi(bmi):
#     if bmi < 18.5:
#         return "underweight"
#     elif bmi < 25:
#         return "Normal"
#     elif bmi < 30:
#         return "Obese"
# print(classify_bmi(24))

# def greet(name="Student"):
#     print("Hello", name)

# greet()
# greet("GWEN")

# def health_check(temperature, has_cough):
#     if temperature > 38 and has_cough:
#         return "Possible flu, see a doctor"
#     elif temperature > 38:
#         return "fever detected, monitor closely"
#     elif has_cough:
#         return "Mild cough, rest and hydrate"
#     else:
#         return " No Symptoms detected"
    
# print(health_check(39, True))

# def assistant(user_input):
#     user_input = user_input.lower()

#     if "hello" in user_input:
#         return "hi there! how can i help you"
#     elif "weather" in user_input:
#         return "its sunny day"
#     elif "time" in user_input:
#         return "time to code"
#     elif "bye" in user_input:
#         return "Goodbye"
#     else:
#         return "sorry, idont understand"
# while True:
#     text = input(" YOU: ")
#     if text.lower() == 'quit':
#         break
#     print("Assistant:", assistant(text))

def check_adoption_ready (species, age_months, vaccinated):
    if species not in  ["dog", "cat"]:
        return "Unsupported species"
    elif not vaccinated:
        return "Not ready: needs vaccination"
    elif age_months < 2:
        return "Not ready: to young"
    else:
        return "Ready for adoption"
    
dog_list=[]
cat_list=[]
waiting_for_vaccination = 0

while True:
    species_input = input("Enter animal species (dog/cat, or 'done' to stop): ").strip(). lower()

    if species_input == "done":
        break

    name = input("Enter animal's name").strip()
    age_input = int(input("Enter age in months"))
    vaccinated_input = input("is the animal vaccinated? (yes/no)").strip().lower()

    is_vaccinated = vaccinated_input == "yes"
    
    result = check_adoption_ready (species_input, age_input, is_vaccinated)

    if result == "Ready for adoption":
        if species_input == "dog":
            dog_list.append(name)
        elif species_input == "cat":
            cat_list.append(name)
        print(name + ": Ready for adoption")
    elif result == "Not ready: needs vaccination":
        waiting_for_vaccination +=1
        print(name + ": not ready needs vaccination")
    elif result == ": Not ready to young":
        print(name + ": Not ready, too young for adoption")

    else:
        print(name + "Unsupported species, not added on the list")
    print()

    print("Dog list", dog_list)
    print("cat list", cat_list)
    print("Animals waiting on vaccination", waiting_for_vaccination)

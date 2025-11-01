try:
    text = input("Input a sentance, letters only: ")
    assert all(char.isalpha() or char.isspace() for char in text)
except:
    print("Your input isn't letters only!")
else:
    print(f"Your sentance is {text}")
finally:
    print("The program finished")
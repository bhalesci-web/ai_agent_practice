from functions.write_file import write_file

test_1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(f"Result from write_file(calculator, lorem.txt, wait, this isn't lorem ipsum):")
print(test_1)

test_2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print("Result from test_2:")
print(test_2)

test_3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print("Result from test_3:")
print(test_3)
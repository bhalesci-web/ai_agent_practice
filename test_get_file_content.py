from functions.get_file_content import get_file_content


# Test 1: lorem.txt (truncation test)
result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

# Test 2: main.py
result = get_file_content("calculator", "main.py")
print(f"\nmain.py length: {len(result)}")
print(f"main.py error: {result if result.startswith('Error') else False}")
print(result)

# Test 3: nested file in subdirectory
result = get_file_content("calculator", "pkg/calculator.py")
print(f"\npkg/calculator.py length: {len(result)}")
print(f"pkg/calculator.py error: {result if result.startswith('Error') else False}")
print(result)

# Test 4: path outside working directory (should return error)
result = get_file_content("calculator", "/bin/cat")
print(f"\n/bin/cat length: {len(result)}")
print(f"/bin/cat error: {result if result.startswith('Error') else False}")

# Test 5: file that doesn't exist (should return error)
result = get_file_content("calculator", "pkg/does_not_exist.py")
print(f"\npkg/does_not_exist.py length: {len(result)}")
print(f"pkg/does_not_exist.py error: {result if result.startswith('Error') else False}")
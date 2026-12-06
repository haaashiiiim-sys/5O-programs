# Original program

def check_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


# Test cases

numbers = [2, 5, 8, 11, 0]

print("Original Program Results:")

for n in numbers:
    print(n, ":", check_even(n))


# Improved version

def improved_even(n):
    return n % 2 == 0


print("\nImproved Program Results:")

for n in numbers:
    print(n, ":", improved_even(n))


# Compare results

print("\nComparison:")

for n in numbers:

    if check_even(n) == improved_even(n):
        print(n, "- Test Passed")

    else:
        print(n, "- Test Failed")

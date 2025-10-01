# list_comprehension_practice.py
# One-file Python: practice with list comprehensions

def generate_squares(nums):
    # example: create a list of squares for given numbers
    return [n*n for n in nums]

def even_numbers(nums):
    # filter only even numbers
    return [n for n in nums if n % 2 == 0]

def uppercase_strings(strings):
    # transform to uppercase
    return [s.upper() for s in strings]

def main():
    print("List Comprehension Practice (One-file)")
    
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    words = ["python", "lists", "comprehension"]

    print("Original nums:", nums)
    print("Squares:", generate_squares(nums))

    print("Even numbers:", even_numbers(nums))

    print("Uppercased words:", uppercase_strings(words))

if __name__ == "__main__":
    main()
  

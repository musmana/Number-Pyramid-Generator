# Number Pyramid Generator

print("=" * 50)
print("        NUMBER PYRAMID GENERATOR")
print("=" * 50)
print("Enter the number of rows to generate a pyramid pattern.")
print("Enter a negative number to exit the program.")
print()

while True:
    # Get user input
    rows = int(input("Enter number of rows: "))
    
    # Check for negative number to exit
    if rows < 0:
        print("👋 Thank you for using the Pyramid Generator! Goodbye!")
        break
    
    # Validate input
    if rows == 0:
        print("❌ Please enter a positive number!")
        continue
    
    if rows > 20:
        print("⚠️  That's a large pyramid! It might not display properly.")
        continue
    
    print(f"\n🔺 Generating {rows}-row Number Pyramid:")
    print()
    
    # Method 1: Simple Number Pyramid
    print("Pattern 1: Simple Number Pyramid")
    print("-" * 30)
    
    for i in range(1, rows + 1):
        # Print leading spaces
        print(" " * (rows - i), end="")
        
        # Print numbers
        for j in range(1, i + 1):
            print(j, end=" ")
        
        print()
    
    print()
    
    # Method 2: Reverse Number Pyramid
    print("Pattern 2: Reverse Number Pyramid")
    print("-" * 30)
    
    for i in range(rows, 0, -1):
        # Print leading spaces
        print(" " * (rows - i), end="")
        
        # Print numbers in reverse
        for j in range(1, i + 1):
            print(j, end=" ")
        
        print()
    
    print()
    
    # Method 3: Same Number Pyramid
    print("Pattern 3: Same Number Pyramid")
    print("-" * 30)
    
    for i in range(1, rows + 1):
        # Print leading spaces
        print(" " * (rows - i), end="")
        
        # Print same number
        for j in range(1, i + 1):
            print(i, end=" ")
        
        print()
    
    print()
    
    # Method 4: Incremental Number Pyramid
    print("Pattern 4: Incremental Number Pyramid")
    print("-" * 30)
    
    current_number = 1
    for i in range(1, rows + 1):
        # Print leading spaces
        print(" " * (rows - i), end="")
        
        # Print incremental numbers
        for j in range(1, i + 1):
            print(f"{current_number:2d}", end=" ")
            current_number += 1
        
        print()
    
    print()
    
    # Method 5: Palindrome Number Pyramid
    print("Pattern 5: Palindrome Number Pyramid")
    print("-" * 30)
    
    for i in range(1, rows + 1):
        # Print leading spaces
        print(" " * (rows - i), end="")
        
        # Print increasing numbers
        for j in range(1, i + 1):
            print(j, end="")
        
        # Print decreasing numbers
        for j in range(i - 1, 0, -1):
            print(j, end="")
        
        print()
    
    print("=" * 50)
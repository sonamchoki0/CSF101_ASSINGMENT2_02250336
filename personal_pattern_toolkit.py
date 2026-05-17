# personal_pattern_toolkit.py
# Assignment 2 - Personal Pattern Toolkit

def get_valid_number():
    """Task 1: Validate number between 3 and 9"""
    while True:
        try:
            num = int(input("Enter a number between 3 and 9: "))
            if 3 <= num <= 9:
                return num
            else:
                print("Invalid input. Please enter a number between 3 and 9.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def generate_personal_code(student_id, keyword):
    """Task 2: Generate personal code using first letter of keyword + student ID + last letter"""
    if len(keyword) == 0:
        return f"-{student_id}-"
    first_letter = keyword[0].upper()
    last_letter = keyword[-1].upper()
    return f"{first_letter}-{student_id}-{last_letter}"

def count_character_frequency(name):
    """Task 3: Count character frequency using dictionary (ignore spaces, case-insensitive)"""
    freq = {}
    name_lower = name.lower().replace(" ", "")
    for char in name_lower:
        freq[char] = freq.get(char, 0) + 1
    return freq

def find_unique_vowels_consonants(text):
    """Task 4: Find unique vowels and consonants using lists/sets"""
    vowels_set = set('aeiou')
    text_lower = text.lower().replace(" ", "")
    
    unique_vowels = set()
    unique_consonants = set()
    
    for char in text_lower:
        if char.isalpha():
            if char in vowels_set:
                unique_vowels.add(char)
            else:
                unique_consonants.add(char)
    
    return sorted(unique_vowels), sorted(unique_consonants)

def check_balanced_brackets(expression):
    """Task 5: Check balanced brackets using stack (list)"""
    bracket_pairs = {')': '(', '}': '{', ']': '['}
    stack = []
    
    for char in expression:
        if char in '({[':
            stack.append(char)
        elif char in ')}]':
            if not stack:
                return False
            if stack[-1] != bracket_pairs[char]:
                return False
            stack.pop()
    
    return len(stack) == 0

def process_keyword_queue(keyword):
    """Task 6: Process keyword tasks in FIFO order using queue (list)"""
    queue = list(keyword)
    results = []
    
    while queue:
        char = queue.pop(0)  # Dequeue from front
        results.append(f"Processing: Analyse {char}")
    
    return results

def print_number_pattern(number):
    """Task 7: Generate number triangle using loops"""
    pattern_lines = []
    for i in range(1, number + 1):
        line = ' '.join(str(j) for j in range(1, i + 1))
        pattern_lines.append(line)
    return pattern_lines

def recursive_digit_sum(student_id):
    """Task 8: Calculate sum of digits using recursion"""
    # Convert to string to handle digits individually
    student_id_str = str(student_id)
    
    # Base case
    if len(student_id_str) == 0:
        return 0
    
    # Recursive case: first digit + sum of remaining digits
    return int(student_id_str[0]) + recursive_digit_sum(student_id_str[1:])

def display_summary(student_id, name, keyword, number, bracket_expr, 
                    personal_code, char_freq, unique_vowels, unique_consonants,
                    is_balanced, queue_results, pattern_lines, digit_sum):
    """Display all results in a formatted way"""
    print("\n" + "="*50)
    print("Personal Pattern Toolkit - Summary")
    print("="*50)
    
    print(f"\nPersonal Code: {personal_code}")
    
    print("\nCharacter Frequency:")
    for char, count in sorted(char_freq.items()):
        print(f"  {char}: {count}")
    
    print(f"\nUnique Vowels: {', '.join(unique_vowels) if unique_vowels else 'None'}")
    print(f"Unique Consonants: {', '.join(unique_consonants) if unique_consonants else 'None'}")
    
    print(f"\nBalanced Brackets: {'Yes' if is_balanced else 'No'}")
    
    print("\nQueue Processing:")
    for result in queue_results:
        print(f"  {result}")
    
    print("\nNumber Pattern:")
    for line in pattern_lines:
        print(f"  {line}")
    
    print(f"\nRecursive Digit Sum of Student ID: {digit_sum}")
    print("="*50)

def main():
    """Main function to run the program"""
    print("Personal Pattern Toolkit\n")
    
    # Task 1: Input handling
    student_id = input("Enter Student ID: ")
    full_name = input("Enter Full Name: ")
    keyword = input("Enter Keyword: ")
    number = get_valid_number()
    bracket_expr = input("Enter bracket expression: ")
    
    # Task 2: Generate personal code
    personal_code = generate_personal_code(student_id, keyword)
    
    # Task 3: Character frequency
    char_freq = count_character_frequency(full_name)
    
    # Task 4: Unique vowels and consonants
    unique_vowels, unique_consonants = find_unique_vowels_consonants(keyword)
    
    # Task 5: Bracket checking using stack
    is_balanced = check_balanced_brackets(bracket_expr)
    
    # Task 6: Queue processing
    queue_results = process_keyword_queue(keyword)
    
    # Task 7: Number pattern
    pattern_lines = print_number_pattern(number)
    
    # Task 8: Recursive digit sum
    digit_sum = recursive_digit_sum(student_id)
    
    # Display all results
    display_summary(student_id, full_name, keyword, number, bracket_expr,
                    personal_code, char_freq, unique_vowels, unique_consonants,
                    is_balanced, queue_results, pattern_lines, digit_sum)

# Run the program
if __name__ == "__main__":
    main()
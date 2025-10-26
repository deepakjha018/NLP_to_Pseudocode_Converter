def generate_pseudocode(intent):
    pseudocode_templates = {
        "find_largest": """START
SET max = list[0]
FOR each element in list:
    IF element > max THEN
        max = element
PRINT max
END""",

        "find_smallest": """START
SET min = list[0]
FOR each element in list:
    IF element < min THEN
        min = element
PRINT min
END""",

        "find_sum": """START
SET sum = 0
FOR each element in list:
    sum = sum + element
PRINT sum
END""",

        "find_average": """START
SET sum = 0
FOR each element in list:
    sum = sum + element
SET avg = sum / length(list)
PRINT avg
END""",

        "count_even": """START
SET count = 0
FOR each element in list:
    IF element % 2 == 0 THEN
        count = count + 1
PRINT count
END""",

        "count_odd": """START
SET count = 0
FOR each element in list:
    IF element % 2 != 0 THEN
        count = count + 1
PRINT count
END""",

        "sort_list": """START
FOR i = 0 to length(list) - 1:
    FOR j = i + 1 to length(list):
        IF list[i] > list[j] THEN
            SWAP list[i], list[j]
PRINT list
END""",

        "reverse_list": """START
SET reversed = []
FOR i = length(list)-1 DOWNTO 0:
    APPEND list[i] TO reversed
PRINT reversed
END""",

        "search_element": """START
INPUT target
SET found = False
FOR each element in list:
    IF element == target THEN
        found = True
        BREAK
IF found THEN PRINT "Found" ELSE PRINT "Not Found"
END""",

        "find_factorial": """START
INPUT n
SET fact = 1
FOR i = 1 to n:
    fact = fact * i
PRINT fact
END""",

        "check_prime": """START
INPUT n
SET flag = True
FOR i = 2 to n/2:
    IF n % i == 0 THEN
        flag = False
        BREAK
IF flag THEN PRINT "Prime" ELSE PRINT "Not Prime"
END""",

        "fibonacci_sequence": """START
INPUT n
SET a = 0, b = 1
FOR i = 1 to n:
    PRINT a
    SET temp = a + b
    a = b
    b = temp
END""",

        "swap_two_numbers": """START
INPUT a, b
SET temp = a
a = b
b = temp
PRINT a, b
END""",

        "linear_search": """START
INPUT target
FOR i = 0 to length(list)-1:
    IF list[i] == target THEN
        PRINT "Found at index", i
        BREAK
END""",

        "binary_search": """START
INPUT target
SET low = 0, high = length(list)-1
WHILE low <= high:
    mid = (low + high) / 2
    IF list[mid] == target THEN
        PRINT "Found at index", mid
        BREAK
    ELSE IF list[mid] < target THEN
        low = mid + 1
    ELSE
        high = mid - 1
END""",

        "reverse_string": """START
INPUT string
SET reversed = ""
FOR i = length(string)-1 DOWNTO 0:
    reversed = reversed + string[i]
PRINT reversed
END""",

        "palindrome_check": """START
INPUT string
IF string == reverse(string) THEN
    PRINT "Palindrome"
ELSE
    PRINT "Not Palindrome"
END""",

        "uppercase_string": """START
INPUT string
SET upper = string converted to uppercase
PRINT upper
END""",

        "lowercase_string": """START
INPUT string
SET lower = string converted to lowercase
PRINT lower
END""",

        "count_words": """START
INPUT string
SET words = split string by spaces
PRINT length(words)
END""",

        "count_vowels": """START
INPUT string
SET count = 0
FOR each character in string:
    IF character in 'aeiouAEIOU' THEN
        count = count + 1
PRINT count
END""",

        "count_consonants": """START
INPUT string
SET count = 0
FOR each character in string:
    IF character is alphabet AND character not in 'aeiouAEIOU' THEN
        count = count + 1
PRINT count
END""",

        "max_in_matrix": """START
SET max = matrix[0][0]
FOR each row in matrix:
    FOR each element in row:
        IF element > max THEN
            max = element
PRINT max
END""",

        "min_in_matrix": """START
SET min = matrix[0][0]
FOR each row in matrix:
    FOR each element in row:
        IF element < min THEN
            min = element
PRINT min
END""",

        "sum_of_matrix": """START
SET sum = 0
FOR each row in matrix:
    FOR each element in row:
        sum = sum + element
PRINT sum
END""",

        "transpose_matrix": """START
SET transpose = empty matrix
FOR i = 0 to rows-1:
    FOR j = 0 to cols-1:
        transpose[j][i] = matrix[i][j]
PRINT transpose
END""",

        "determinant_matrix": """START
INPUT matrix
COMPUTE determinant using recursive method or formula
PRINT determinant
END""",

        "check_even_number": """START
INPUT n
IF n % 2 == 0 THEN
    PRINT "Even"
ELSE
    PRINT "Odd"
END""",

        "check_odd_number": """START
INPUT n
IF n % 2 != 0 THEN
    PRINT "Odd"
ELSE
    PRINT "Even"
END""",

        "power_of_number": """START
INPUT base, exponent
SET result = 1
FOR i = 1 to exponent:
    result = result * base
PRINT result
END""",

        "gcd_numbers": """START
INPUT a, b
WHILE b != 0:
    temp = b
    b = a % b
    a = temp
PRINT a
END""",

        "lcm_numbers": """START
INPUT a, b
SET lcm = (a * b) / gcd(a,b)
PRINT lcm
END""",

        "prime_in_range": """START
INPUT low, high
FOR i = low to high:
    SET flag = True
    FOR j = 2 to i/2:
        IF i % j == 0 THEN
            flag = False
            BREAK
    IF flag THEN PRINT i
END""",

        "fibonacci_nth": """START
INPUT n
SET a = 0, b = 1
FOR i = 2 to n:
    temp = a + b
    a = b
    b = temp
PRINT b
END""",

        "factorial_recursive": """START
FUNCTION factorial(n):
    IF n == 0 OR n == 1 THEN RETURN 1
    ELSE RETURN n * factorial(n-1)
INPUT n
PRINT factorial(n)
END""",

        "sum_natural_numbers": """START
INPUT n
SET sum = 0
FOR i = 1 to n:
    sum = sum + i
PRINT sum
END""",

        "multiplication_table": """START
INPUT n
FOR i = 1 to 10:
    PRINT n, "*", i, "=", n*i
END""",

        "decimal_to_binary": """START
INPUT n
SET binary = ""
WHILE n > 0:
    binary = (n % 2) + binary
    n = n // 2
PRINT binary
END""",

        "binary_to_decimal": """START
INPUT binary
SET decimal = 0
SET power = 0
FOR i = length(binary)-1 DOWNTO 0:
    decimal = decimal + (int(binary[i]) * 2^power)
    power = power + 1
PRINT decimal
END""",

        "swap_without_temp": """START
INPUT a, b
a = a + b
b = a - b
a = a - b
PRINT a, b
END""",

        "armstrong_number": """START
INPUT n
SET sum = 0
SET temp = n
WHILE temp > 0:
    digit = temp % 10
    sum = sum + digit^3
    temp = temp // 10
IF sum == n THEN PRINT "Armstrong" ELSE PRINT "Not Armstrong"
END""",

        "perfect_number": """START
INPUT n
SET sum = 0
FOR i = 1 to n-1:
    IF n % i == 0 THEN
        sum = sum + i
IF sum == n THEN PRINT "Perfect" ELSE PRINT "Not Perfect"
END""",

        "reverse_number": """START
INPUT n
SET rev = 0
WHILE n > 0:
    rev = rev * 10 + n % 10
    n = n // 10
PRINT rev
END""",

        "sum_digits": """START
INPUT n
SET sum = 0
WHILE n > 0:
    sum = sum + n % 10
    n = n // 10
PRINT sum
END""",

        "count_digits": """START
INPUT n
SET count = 0
WHILE n > 0:
    count = count + 1
    n = n // 10
PRINT count
END""",

        "check_leap_year": """START
INPUT year
IF year % 4 == 0 AND (year % 100 != 0 OR year % 400 == 0) THEN
    PRINT "Leap Year"
ELSE
    PRINT "Not Leap Year"
END""",

        "odd_even_list": """START
SET odd_list = []
SET even_list = []
FOR each element in list:
    IF element % 2 == 0 THEN
        APPEND element TO even_list
    ELSE
        APPEND element TO odd_list
PRINT "Odd:", odd_list
PRINT "Even:", even_list
END""",

        "largest_three_numbers": """START
INPUT a, b, c
SET max = a
IF b > max THEN max = b
IF c > max THEN max = c
PRINT max
END""",

        "smallest_three_numbers": """START
INPUT a, b, c
SET min = a
IF b < min THEN min = b
IF c < min THEN min = c
PRINT min
END""",

        "sum_array": """START
SET sum = 0
FOR each element in array:
    sum = sum + element
PRINT sum
END""",

        "reverse_array": """START
SET reversed = []
FOR i = length(array)-1 DOWNTO 0:
    APPEND array[i] TO reversed
PRINT reversed
END""",

        "count_occurrences": """START
INPUT element
SET count = 0
FOR each item in list:
    IF item == element THEN
        count = count + 1
PRINT count
END""",

        "find_index": """START
INPUT element
FOR i = 0 to length(list)-1:
    IF list[i] == element THEN
        PRINT "Index:", i
        BREAK
END""",

        "unknown": "⚠️ Sorry, I couldn’t understand the instruction. Please try rephrasing."
    }

    return pseudocode_templates.get(intent, pseudocode_templates["unknown"])

"""-reg ex  is a string pattern which is  used to check if a string contains the speccifie pattern 
 -re is apredifined modules in python which is used for string related functionalities
 -we need to import re module for doing regex functions
 
 srtingpattern:
  for creacting any string pattern 
  
  
meta charaters:
 meta characters gives special meaning for thta pattern
 
 ex:
  []- set of characters
  ^- checking with starting word
  $ - checking with end word
  .- checking any character
  * - zero or more occurances
  {} - exxact specific number of occurance.
  
  
  specificc sequences:
  \d - returns a match if any digits present in string i.e 0 to 9
  \D - returns a match if string doesnot contain any digits i.e 0 to 9
  \s - rtuens a macth if string contain any space
  \S - return a match if strimg doesnot
  
  
  sets:
   [pvm], [a-p],[123],[1-6],[^pvm],[0-9][0-9],[a-zA-Z]
   
   
   some imp regex functions :
   find all() - syntax: import re
                 variable_name = re.findall("pattern",original_string)
   search() - syntax: variable_name = re.search("pattern",original_string)
   split() - syntax: variable_name = re.split("pattern",original_string)
   sub() - syntax: variable_name = re.sub("pattern", "replacement", original_string)
   match() - syntax: variable_name = re.match("pattern",original_string)
   fullmatch() - syntax: variable_name = re.fullmatch("pattern",original_string)"""
"""import re 
x= "python regular expression python"
y = re.findall("python",x)
print(y)

import re
a = "python regular expression python"
b = re.findall("[py]",a)
print(b)
a = re.findall("[^g]",x)
print(a)

m = " python lab bangalore lb is a laab"

n = re.findall("la+b",m)
print(n)"""

'''
#task-2
string = "fizz buzz buzz fizz suzz 1287965 mizz tuzz 4567876"

# 1. print all 'fizz' present in string
words = string.split()
fizz_words = [word for word in words if word == "fizz"]
print("All fizz:", fizz_words)

# 2. print all digits present in string
import re
digits = re.findall(r"\d+", string)
print("All digits:", digits)

# 3. print 1 to 5 digits present in string
digits_1_to_5 = [d for d in digits if 1 <= len(d) <= 5]
print("Digits with length 1 to 5:", digits_1_to_5)

# 4. Print all characters except 4 to 10 digits
# (Assuming this means exclude characters at positions 4 to 10 in the string)
excluded = string[:4] + string[10:]
print("String excluding characters 4 to 10:", excluded)

# 5. print starting word if word is starting with fizz
fizz_start = [word for word in words if word.startswith("fizz")]
print("Words starting with fizz:", fizz_start)

# 6. print end word if word is ending with 4567876
end_word = [word for word in words if word.endswith("4567876")]
print("Words ending with 4567876:", end_word)'''







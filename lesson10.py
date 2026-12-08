#Collection of Customer information
name= input("Enter Customer name:")
location= input("Enter Customer Location:")
product= input("Enter Product ordered:")
message= input("Enter  Customer Message ")

# Cleaning Customer Information
name= name.strip().title()
product= product.strip().lower()
location = location.strip().upper()
message= message.strip()

# Name Lenght
name_length= len(name)

# Count words in message
words= message.split()
word_count= len(words)

#Replace Words
old_word= input("Enter the word you want to Replace:")
new_word = input("Enter the replacement word:")
updated_message= message.replace(old_word,new_word)

# Search customer Keyword
keyword= input("Enter Keyword to search for:")
if keyword.lower() in message.lower():
    search_result="Keyword Found!"
else:
    search_result="Keyword Not Found!"

# Display the report
print("\n ---- Customer Order Report----")
print(f"Customer Name {name}")
print(f"Customer Location: {location}")
print(f"Customer product: {product}")
print(f"Customer Name Length: {name_length}")

print(f"\nCustomer message: {message}")
print(f"Words: {words}")
print(f"Number of words: {word_count}")

print(f"\nUpdated message: {updated_message}")
print(f"Search result: {search_result}")
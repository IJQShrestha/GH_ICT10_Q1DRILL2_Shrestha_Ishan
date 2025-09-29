# working with strings

from pyscript import display, document


def sample_function(e):
    name = document.getElementById('text1').value

    age = document.getElementById('text2').value
    
    school = document.getElementById('text3').value

    # multiline strings for profile
    message = f"""
    Student Profile
    Name:\t {name}
    Age:\t {age}
    School:\t {school}

    """
    # show result
    display(message, target="output")



"""
# from pyscript import display

sample_multiline_strings = '''
Hello world
'''

# display (sample_multiline_strings)

print(sample_multiline_strings)

sample_string = 'Harvey\'s Umbrella is \npink'

print (sample_string)

sample_string2 = 'Operatio\rn Brotherhood'

print(sample_string2)

sample_string3 = 'C:\\Desktop\\Users'

print(sample_string3)

sample_string4 = 'Ho'

print(sample_string4 * 5)

longest = 'pneumonoultramicroscopicsilicovolcanoconiosis'

print(longest[44])
print(len(longest))

sample_string5 = '   Ishan Justice Q. Shrestha'

print(sample_string5.strip())

sections = ['Sapphire', 'Ruby', 'Emerald', 'Topaz']
sample_join = 'The sections in JHS are'

print(sample_join, ','.join(sections))

sample_string6 = 'I love JavaScript'

print(sample_string6.replace('JavaScript','Python'))

vito_favorite_book = 'harry potter by j.k rowling'

print(vito_favorite_book.capitalize())
print(vito_favorite_book.title())
print(vito_favorite_book.lower())
print(vito_favorite_book.upper())
print(vito_favorite_book.swapcase()
"""
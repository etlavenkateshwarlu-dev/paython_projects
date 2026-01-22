'''
14.Convert a string to an integer and handle errors.

'''

def convert_string_to_int(s1):
    try:
        new_s1=int(s1)
        print(f'type is {type(new_s1)}')
    except ValueError:
        print('Please enter valid value')

convert_string_to_int("-101a")

import time
a = input('enter a number: ')
print('loading...')
time.sleep(2)
print('the primitive type is: ',type(a))
print('is it a number: ',a.isdigit())
print('does it have only spaces: ',a.isspace())
print('is it title case: ',a.istitle())
print('is it decimal: ',a.isdecimal())
print('is it a letter:',a.isalpha())
print('is it lowercase :',a.islower())
if a.isupper():
    print('does not have spaces')
else:
    print('thas spaces')
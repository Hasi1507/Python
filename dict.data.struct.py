Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> d[100]="srinu"
Traceback (most recent call last):
  File "<pyshell#0>", line 1, in <module>
    d[100]="srinu"
NameError: name 'd' is not defined. Did you mean: 'id'?
>>> d={100:"durga",200:"ravi",300:"shiva"}
>>> print(d)
{100: 'durga', 200: 'ravi', 300: 'shiva'}
>>> del d[100]
>>> print(d)
{200: 'ravi', 300: 'shiva'}
>>> 
>>> 
>>> print(d)
{200: 'ravi', 300: 'shiva'}
>>> d.clear()
>>> print(d)
{}
>>> 
>>> 
>>> del d
>>> print(d)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    print(d)
NameError: name 'd' is not defined. Did you mean: 'id'?
>>> 

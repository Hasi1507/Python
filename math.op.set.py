Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> x={10,20,30,40}
>>> y={30,40,50,60}
>>> print(x.union(y))
{40, 10, 50, 20, 60, 30}
>>> print(x|y)
{40, 10, 50, 20, 60, 30}
>>> 
>>> x
{40, 10, 20, 30}
>>> print(x.intersection(y))
{40, 30}
>>> print(x&y)
{40, 30}
>>> 
>>> print(x.difference(y))
{10, 20}
>>> print(x-y)
{10, 20}
>>> print(y-x)
{50, 60}
>>> 
>>> print(x.symmetric_difference(y))
{10, 50, 20, 60}
>>> print(x^y)
{10, 50, 20, 60}

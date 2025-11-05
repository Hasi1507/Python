Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> s={10,20,30}
>>> l=[40,50,60,10]
>>> s.update(l,range(5))
>>> print(s)
{0, 1, 2, 3, 4, 40, 10, 50, 20, 60, 30}

Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
a=20
print(a)
20
b=26
print(b)
26
print(a+b)
46
a=10
print(A)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    print(A)
NameError: name 'A' is not defined. Did you mean: 'a'?
print(a)
10
#python is case sensitive
#do not start with a variable at number
10d=20
SyntaxError: invalid decimal literal
c8=26
print(c8)
26
a012345=6789
print(a012345)
6789
name="devi"
print(name)
devi
#it print the value in "",so dont use ""
_a=26
print(_a)
26
# _is special character can be used anyway
_=19

print(_)
19
#del
a=19
print(a)
19
del(a)
print(a)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: '_a'?
#other character should be given in string
email="devisribhogadi@gmail.com"
print(email)
devisribhogadi@gmail.com
firstname="devi"
print(firstname)
devi
fname=B
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    fname=B
NameError: name 'B' is not defined. Did you mean: 'b'?
frame=b
lname=devisree
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    lname=devisree
NameError: name 'devisree' is not defined
>>> frame="B"
>>> lname="devisree"
>>> print(fname+lname)
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    print(fname+lname)
NameError: name 'fname' is not defined. Did you mean: 'name'?
>>> fname="B"
>>> lname="devisree"
>>> print(fname+lname)
Bdevisree
>>> #if we want space between letters use +""+
>>> fname="devisree"
>>> lname="b"
>>> print(fname+""+lname)
devisreeb
>>> devisreeb
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    devisreeb
NameError: name 'devisreeb' is not defined
>>> print(name)
devi
>>> print(x)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    print(x)
NameError: name 'x' is not defined
>>> print(fname,lname)
devisree b
>>> #do not start with keywords
>>> if=20
SyntaxError: invalid syntax

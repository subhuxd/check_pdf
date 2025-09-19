import hashlib
from difflib import SequenceMatcher

def hash_file(filename1,filename2):
    h1 = hashlib.sha1()
    h2 = hashlib.sha1()
    
    with open(filename1, 'rb') as file:
        chunk = 0
        while chunk != b'':
             chunk = file.read(1024)
             h1.update(chunk)
    with open(filename2, 'rb') as file:
        chunk = file.read(1024)
        while chunk:
            h2.update(chunk)
            chunk = file.read(1024)
        return h1.hexdigest(),h2.hexdigest()
msg1,msg2 = hash_file("math1.pdf","math2.pdf")
if(msg1 != msg2):
        print("these files are not identical")
else:
        print("these files are identical")
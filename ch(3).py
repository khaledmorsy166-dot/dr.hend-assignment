friends_filter = ["Osama", "Wessam", "Amal", "Essam", "Gamal", "Othman"]
def get_names(name) : 
    if name.endswith("m") :
        return name
    else :
        return False

m_name = lambda name : name.endswith("m")
names= filter(m_name,friends_filter)
for n in names :
    print(n)

#============================================================
print("#" * 50 )
friends_map = ["AEmanS", "AAhmedS", "DSamehF", "LOsamaL"]
def remove_char(name ) :
    
       return f"{name[1:-1]}"

cleaned_list= map(remove_char,friends_map)

for  i in cleaned_list :
        print(i)

#======================================
print(40 * "#")
nums =[2,3,7,8]
multi = lambda num1, num2 : num1 * num2 
from functools import reduce

result = reduce(multi, nums)
print (result) 
#=======================================
print(40 * '#')
x = " hello python "
vowls = ["a","o","u" , "i","e"]

def removevowls(x) :
    result =""
    for ch in x :
         if ch not in  vowls :
              result += ch
    return result

print(removevowls(x))

#=============================================

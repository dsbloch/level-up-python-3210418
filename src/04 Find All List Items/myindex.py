

def multiindex(mylist,item):
  place = 0
  listcount
  indices =[]
  newlist = []
  for thing in mylist:
    if isinstance(thing,list):
        newlist.append(place)
    elif item == thing:
      newlist.append(place)
      place +=1
    else:
      place +=1
  return indices

mylist = [["apple", "apple", "grape"], ["grape", "pear", "grape","lemon"],"lemon", "grape"]  
print(multiindex(mylist,"grape"))
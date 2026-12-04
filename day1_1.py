def solver():
    input = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    values = {}
    top = []
    count = 0
    highest = 0
    total = 1
    for id in input: #count the amount of IDs
            values[id] = values.get(id, 0) + 1
        
    while len(top) <3:
        for value in values: #find top 3 highest values
            if values[value] >= count:
                count=values[value]
                highest=value
        
        top.append(highest)  
        values.pop(highest)  
        highest=0
        count = 0
    
    for id in top:
        total *= int(id)
    print(total)
    
solver()
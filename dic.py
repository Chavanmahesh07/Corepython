dict = {'Rohan','johan','ram'} #list

staff = {
          'fullname':'rohan',
          'profession':'python devolper',
          'exprience':12  
        }
#access values from dict
print(staff.get('profession'))

#return all keys
print(staff.keys())

#change values
staff['exprience']='15'

 #add new keys and values 
staff['city']='pune'
staff['salary']='12 lpa'

#change value with update function
staff.update({'fullname':'mahesh'})

#remove item with specific key
staff.pop('exprience')

#remove last inserted item
#staff.popitem()
print(staff)

#del staff

#staff.clear
#print(staff.clear)
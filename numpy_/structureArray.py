import numpy as np
a=np.array([('Aadarsh',20,52.4),('Suhani',21,50.5)],dtype=[('name','U15'),('age','i4'),('wt','f4')])
#print(a)
#[('Aadarsh', 20, 52.4) ('Suhani', 21, 50.5)]
#print(a[0]['age'])
#20
"""
for i in a:
    print(i['name'])
"""
'''
a[1]['wt']=50.2
#print(a)
[('Aadarsh', 20, 52.4) ('Suhani', 21, 50.2)]
'''
#print(a['age'])
#[20 21]

a['age']=20
#print(a)
#[('Aadarsh', 20, 52.4) ('Suhani', 20, 50.5)]

''' other ways of data type creation'''
b=np.array([('Ashwathama',19,61.5),('Karan',21,57.9)],dtype=('U15,i4,f4'))    # in a single string separated by comma
#print(b[1]['f1'])
#21

c=np.array([('Nailah',19,65.5),('Karan',21,57.9)],dtype={'names':('candidate','age','wt'), 'formats':('U10','i4','f4')})
#print(c)
#print(c['candidate'])
#['Nailah' 'Karan']

'''Not a preferred way'''
'''
d=np.array([('Mihir',19,55.2),('Ritesh',21,60.1)],dtype={'name':('U10',0),'age':('i4',1),'wt':('f4',2)})
print(d['name'])
#['\Ucccd134d䉜hir' '\U66661552䉰tesh']
'''

#Dict initialisation
student={'name': 'sayana', 'age':'22'}
print(student)
print(sorted(student))
print(sorted(student.values()))

#merge two dictionaries (only diff key value pairs merge)
teacher={'school': 'sentry', 'college':'GCE'}
mergedic=student.copy()
mergedic.update(teacher)
print(mergedic)

#invert keys and values
reverse={}
for key,value in teacher.items():
    reverse[value]=key
print(reverse)

rev={value:key for key,value in student.items()}
print(rev)

#remove a key
student.pop('age')
print(student)

del teacher['school']
print(teacher)

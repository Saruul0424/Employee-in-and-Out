class Employee:

  #Initalizing
  def __init__(self):
    print('Employee Created')
  #Calling destructor
  def __def__(self):
    print('Destructor Created')

def create_obj():
  print('Making Object...')
  obj = Employee()
  print('function end...')
  return obj


print('Calling Create_object() function...')
obj = create_obj()
print('Program end...')
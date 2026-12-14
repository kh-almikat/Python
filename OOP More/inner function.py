#function is the first class object
def outer_fun():
    print('standing the double decker')

    def inner_fun():
        print('inside the inner')
        return 3000
    
    return inner_fun

print(outer_fun()) # call only outer function
print(outer_fun()()) # call outer and inner function

def do_something(work):
    print('work started')
    print(work)

    print('work ended')

#do_something (2)
do_something('ami busy')
def coding():
    print('coding in python')
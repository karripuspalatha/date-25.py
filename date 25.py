python: python is a high level interpreted, general purpose prgm language1

1 int: integere data type is used whole numbers

features: 1 the integer data type immutable
          2 Non iterable
          3 Indexing is not supported
          4 slicing is not supported
          5 len() function can not be used

ex: 1 a=33
      print(a)
      print(type(n))
    

   2 a=10
     b=30
    print(type(a))
    print(type(b))

  3 emp_id=21
    emp_salary=30000
    emp_age=25
    
    print(emp_id)
    print(emp_salary)
    print(emp_age)


2 what is float:float data type used to store decimal or fractional numbers
   
features: 1 float are immutable
          2 float are non iterable
          3 indexing is not supported
          4 slicing not supported
          5 len() function is not applicable
   
ex: 1 n=float
     print(type(n))
     print(n)
    
    2 n=45.0
      print(n)
      print(type(n))
      print(id(n))
  
    3 n=100/2
      print(n)
     print(type(n))
     print(id(n))


3 boolean: boolean data types store only two possible values
       
  features: 1  float is immutable
            2 non- iterable
            3 Indexing is not supported
            4 slicing not supported
            5 fun can not be used
   
ex: 1 a1=100
      a2=200
      result=a2<a1
      print(result)

   2   is_student = true
       print(is_student)
   
   3   age=20
       print(age >= 18)


4 complex:a complex number consists of real and imaginary part
      
 features: 1 Immutable
           2 non-iterable
           3 index and slicing not supported
           4 function can not be used

ex: 1 n=complex
      print(type(n))
      print(n)
      print(id(n))

    2 h=10+3j
      print(h.real)
      print(h.img)


5 string: sequance of character enclolsed between quationmarks
    
 features:1 Immutable data type
          2 string support indexing and slicing
          3 string length and orderd
          4 string itarable

ex: 1 n=str()
     print n()
     print (type(n))
     print(id(n))

   2 n="pooja"
     print(n)
    
   3 h="sequence"
     for x in h:
       print(x)



6 dictionary:a dictionary data type in python that stores data in the form of key-value pairs.
     
features:1 store data as key-value pairs
         2 keys are unique,no duplicates allowed
         3 Indexing and slicing not support
         4 Iterable
         5 mutable data type

ex: 1  student={ 
                 "name":"pooja",
                 "age":21,
                "course":"python"

                }
print(student)


list: collection of multiple items stored in a singile variable
     
features: 1  list is orederd
          2  list is mutable
          3 hetrogenous
          4 allows duplicate values
          5 support indexing and slicing

ex:  1 a=["apple","banana","orange"]
       print(a)
 
     2 a=[1,2]
       a.append(3)"
       a.append(4)
       print(a)

     3 a=[10,"pooja",true,21]
       print(a)

tuple:a tuple is store a multiple items in a singile variable

     features:1 orderd
              2 tuple is immutable
              3 allows duplicate values
              4 tuple generally use less memory

ex: 1 a=("apple","banana","orange")
       print(a)

    2 a=(10,"pooja",true,21)
       print(a)

 set: set is stored multiple items in a singile varable
    
   features:1 set is unorderd
            2 mutable
            3 no duplication values
            4 uses{}
ex: a={1,2,3,4,5}
   print(a)
   





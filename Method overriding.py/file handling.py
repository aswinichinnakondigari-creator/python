"""it is an used the operation is crud (create,read,update,delete)
open:
 it is a predifined  method for opening the files which is used to work with files 
 except two parameters filename,mode.

 close():
  it is a predifined method whichis used to close the file

  syntax:
  variable_name()
 
write mode():
     write mode is used to open ffile and grant the permmission to wite some content
    it will create a file, if file is not avaliable

"""

#f = open('D:/sample.txt','w')
#f.write('1.hello guys\n')
#f.write('2.we are learning write mode')
#f.write('3.This is my latest data')
#f.write('6.  append mode write the content at the end of the files\n')
#f.close()

# reading file conten in read mode
try:
   f =open('D:/sample.txt','r')

   data = f. readline(10)
   print(data)
   print(data[0])
   print(data[1])
   print(data[2])
   f.close()# this  will not reach # it is not optional

except FileNotFoundError as e:
    print(e)
    #f.close() # it is not optional
except:
    print('something went wrong try again ')
     #f.close() # it is not optional
finally:
    f.close()
    print('file closed sucessfully')




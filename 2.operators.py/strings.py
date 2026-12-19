city= 'bengaluru'
print(city)

#indexing technique

print(city[0])  #output b
print(city[8])  #output u
print(city[-9]) # output b
print(city[-1]) #output  u
print(city[-9])  #indexerror :string index out of range
print(city[4:90]) # output (aluru)


#slicing techniques(string_name[start:stop+1])
print(city[0:4]) # output(beng)
print(city[5:9])   #output (luru)
print(city[-9:-5]) #output (beng)
print(city[-1:-5]) #output it is not provide any error
print(city[0:])    #output (bengaluru)
print(city[:9])    #output (bengaluru)
print(city[1:-4])  #output (enga)
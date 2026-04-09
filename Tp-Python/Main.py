lista=[]
res="si"
res3="si"
i=0
quit=1
lista_alumno=[]
materia=[]
while i != quit:
     MateriaLista=[]
     AlumnoLista=[]
     while res3 =="si":
        MateriaLista=[]
        AlumnoLista=[]
        materia=[]
        Alumno=input("ingrese el nombre de un alumno:")
        if Alumno in lista_alumno:
          print("ya existe un alumno con este nombre")
          Alumno=input("ingrese el nombre de un alumno:")
        else:
         lista_alumno.append(Alumno)
         AlumnoLista.append(Alumno)
         res="si"
        while res=="si":
         Materia=input("ingrese el nombre de la materia:")
         if Materia in MateriaLista:
           print("la materia ya existe")
         else:
          MateriaLista.append(Materia)
          Nota=int(input("ingrese la nota que saco el alumno en la materia:"))
          materia.append([Materia,Nota])
  
          res=input("desea añadir una nueva materia si o no: ")
          while res!= "si" and res!= "no":
            print("responda con si o no")
            res=input("desea añadir una nueva materia si o no: ")
        AlumnoLista.append(materia)
        lista.append(AlumnoLista)
        res3=input("desea añadir un nuevo alumno si o no:")
        while res3!= "si"and res3!= "no":
          print("responda con si o no")
          res3=input("desea añadir una nuevo alumno si o no:")
        
     quit=0
print(lista)










# def listaAlumno():
#   if len(lista)==0:
#     print("todavia no se ingresaron alumno a la lista\n")
  
#   else:
#     print(lista)
  
#   return

# def CreatedAlumno():
#   nombre=[]
#   nombre=input("ingrese el nombre del alumno:")
#   if nombre in alumnolista:
#     print("este alumno ya esta cargado")
#     nombre=input("ingrese el nombre de un nuevo alumno:")
#   nombre.lower()
#   print("desea añadir una materia a este alumno")
#   alumnolista.append(nombre)
  

#   lista.append(nombre)
#   return 

# while i != 4:
#   print("1.Ver alumnos\n2.agregar alumno\n3.agregar o modificar nota\n4.salir")
#   res=int(input())
#   if res==1:
#     listaAlumno()
#   elif res==2:
#     CreatedAlumno()
#   elif res==4:
#     i=4
#   else:
#     print("elija una de las 4 opciones ingresando el numero que relacion a las opciones")
# print(lista)
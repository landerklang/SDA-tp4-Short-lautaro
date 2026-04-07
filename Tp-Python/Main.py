lista=[]
res="si"
res2="si"
res3="si"
i=0
quit=1
materia=[]
while i != quit:
     MateriaLista=[]
     AlumnoLista=[]
     while res3 =="si":
        AlumnoLista=[]
        Alumno=input("ingre el nombre de un alumno:")
        AlumnoLista.append(Alumno)
        while res=="si":
         print(AlumnoLista)
         Materia=input("ingrese el nombre de la materia:")
         if Materia in MateriaLista:
           print("la materia ya existe")
         else:
          MateriaLista.append(Materia)
          materia.append(Materia)
          Nota=int(input("ingrese la nota que saco el alumno en la materia:"))
          materia.append(Nota)
          AlumnoLista.append(materia)
          materia=[]
          res=input("desea añadir una nueva materia si o no: ")
          while res!= "si" and res!= "no":
            print("responda con si o no")
            res=input("desea añadir una nueva materia si o no: ")
        lista.append(AlumnoLista)
        res3=input("desea añadir un nuevo alumno si o no:")
        while res3!= "si"and res3!= "no":
          print("responda con si o no")
          res3=input("desea añadir una nuevo alumno si o no:")
        
     quit=0
print(lista)

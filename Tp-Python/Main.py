lista=[]
res="si"
res2="si"
res3="si"
i=0
quit=1
while i != quit:
     MateriaLista=[]
     AlumnoLista=[]
     if len(lista)== 0:
        print(len(lista))
        Alumno=input("ingre el nombre de un alumno:")
        AlumnoLista.append(Alumno)
        res="si"
        while res=="si":
         materia=[]
         Materia=input("ingrese el nombre de la materia:")
         MateriaLista.append(Materia)
         materia.append(Materia)
         Nota=int(input("ingrese la nota que saco el alumno en la materia:"))
         materia.append(Nota)
         AlumnoLista.append(materia)
         res=input("desea añadir una nueva materia si o no: ")
         while res!= "si" and res!= "no":
           print("responda con si o no")
           res=input("desea añadir una nueva materia si o no: ")
        lista.append(AlumnoLista)
     else:
      AlumnoLista=[]
      res2=input("desea añadir un nuevo alumno si o no:")
      while res2!= "si"and res2!= "no":
          print("responda con si o no")
          res2=input("desea añadir una nuevo alumno si o no:")
      while res2 =="si":
        res3="si"
        Alumno=input("ingre el nombre de un alumno:")
        AlumnoLista.append(Alumno)
        while res3 == "si":
          MateriaLista=[]
          materia=[]
          Materia=input("ingrese el nombre de la materia:")
          MateriaLista.append(Materia)
          materia.append(Materia)
          Nota=int(input("ingrese la nota que saco el alumno en la materia:"))
          materia.append(Nota)
          AlumnoLista.append(materia)
          res3=(input("desea añadir una nueva materia si o no:"))
        while res3!= "si"and res3!= "no":
          print("responda con si o no")
          res3=input("desea añadir una nueva materia si o no: ")
        lista.append(AlumnoLista)
        res2=input("desea añadir un nuevon alumno si o no:")
      while res2 != "si" and res2 !="no":
       print("responda con un si o no")
       res2=input("desea añadir un nuevon alumno si o no:")
       print(3)
           
print(lista)

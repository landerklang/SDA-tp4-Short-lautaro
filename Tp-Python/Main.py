lista=[]
res=False
res2=False
i=0
quit=1
while i != quit:
     AlumnoLista=[]
     MateriaLista=[]
     materia=[]
     if len(lista)== 0:
        print(len(lista))
        Alumno=input("ingre el nombre de un alumno:")
        AlumnoLista.append(Alumno)
        Materia=input("ingrese el nombre de la materia:")
        MateriaLista.append(MateriaLista)
        materia.append(Materia)
        Nota=int(input("ingrese la nota que saco el alumno en la materia:"))
        materia.append(Nota)
        AlumnoLista.append(materia)
        while res!=None :
          print(res)
          res=(input(" desea añadir una nueva materia si o no:"))
          if res=="si":
           res=True
           break
          if res=="no":
           res=False
           break
          else: 
           print("responda con si o no")
           res=None
        while res !=False:
            materia=[]
            Materia=input("ingrese el nombre de esta materia:")
            MateriaLista.append(MateriaLista)
            materia.append(Materia)
            Nota=int(input("ingrese la nota que saco el alumno en la materia:"))
            materia.append(Nota)
            AlumnoLista.append(materia)
            while res !=None:
                res=(input(" desea añadir una nueva materia si o no:"))
                if res=="si":
                 res=True
                 break
                if res=="no":
                 res=False
                 break
                else: 
                  print("responda con si o no") 
                  res=None
        lista.append(AlumnoLista)
     res=input("desea añadir un nuevo alumno si o no:")
     while res2 !=None:
        if res=="si":
           res=True
           break
        if res=="no":
           res=True
           quit=0
           break 
        else: 
           print("responda con si o no") 
           res=None
     else:
      AlumnoLista=[]
      MateriaLista=[]
      materia=[]
      Alumno=input("ingre el nombre de un alumno:")
      AlumnoLista.append(Alumno)
      Materia=input("ingrese el nombre de la materia:")
      MateriaLista.append(MateriaLista)
      materia.append(Materia)
      Nota=int(input("ingrese la nota que saco el alumno en la materia:"))
      materia.append(Nota)
      AlumnoLista.append(materia)
      while res!=None :
          print(res)
          res=(input(" desea añadir una nueva materia si o no:"))
          if res=="si":
           res=True
           break
          if res=="no":
           res=False
           break
          else: 
           print("responda con si o no")
           res=None
     while res2 !=False:
            materia=[]
            Materia=input("ingrese el nombre de esta materia:")
            MateriaLista.append(MateriaLista)
            materia.append(Materia)
            Nota=int(input("ingrese la nota que saco el alumno en la materia:"))
            materia.append(Nota)
            AlumnoLista.append(materia)
            while res !=None:
                res=(input(" desea añadir una nueva materia si o no:"))
                if res=="si":
                 res=True
                 break
                if res=="no":
                 res=False
                 break
                else: 
                  print("responda con si o no") 
                  res=None
     lista.append(AlumnoLista)
     res2=input("desea añadir un nuevo alumno si o no:")
     while res2 !=None:
           if res2=="si":
            res2=True
            break
           if res2=="no":
            res2=False
            quit=0
            break 
           else: 
            print("responda con si o no") 
            res2=None
print(lista)

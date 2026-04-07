let lista = [];
let i = 0;
let j = 1;
let res = "si";
let res2 = "si";
let materia = [];
let materias = [];
let ListaAlumno = [];
const prompt = require("prompt-sync")();

while (i != j) {
  materia = [];
  ListaMateria = [];
  ListaAlumno = [];
  while (res == "si") {
    alumno = [];
    nombre = prompt("ingrese el nombre del alumno:");
    alumno.push(nombre);
    ListaAlumno.push(alumno);
    res2 = "si";
    while (res2 == "si") {
      MateriaNota = [];
      materia = prompt("ingrese el nombre de la materia:");
      materias.push(materia);
      MateriaNota.push(materia);
      materia = parseInt(
        prompt("ingrese la nota que saco el alumno en la materia:"),
      );
      MateriaNota.push(materia);
      alumno.push(MateriaNota);
      res2 = prompt("quiere añadir una nueva materia:");
      while (res2 != "si" && res2 != "no") {
        console.log("responda con un si o no");
        res2 = prompt("quiere añadir una nueva materia");
      }
    }
    lista.push(alumno);
    res = prompt("quiere añadir un nuevo alumno si o no:");
    while (res != "si" && res != "no") {
      console.log("responda con un si o no");
      res = prompt("quiere añadir un nuevo alumno si o no");
    }
  }
  console.log(lista);
  j = 0;
}

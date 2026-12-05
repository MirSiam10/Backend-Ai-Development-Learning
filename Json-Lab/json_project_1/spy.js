var firstName = prompt("First Name Please");
var lastName = prompt("Last Name Please");
var age = prompt("Age Please");
var height = prompt("Your Height Please")
var petName = prompt("Pet Name Please")
alert("Thank you so much for the informations");

var nameCond = null;
var ageCond = null;
var petCond = null;
var heightCond = null;


if(firstName[0]===lastName[0]){
  nameCond = true;
} else{
  nameCond = false;
}

if(age > 20 && age <30){
  ageCond = true;
}else{
  ageCond= false;
}

if(height > 170){
  heightCond = true;
}else{
  heightCond= false;
}

if(petName[petName.length-1]==='y'){
  petCond = true;
}else{
  petCond= false;
}


if(nameCond && ageCond && heightCond && petCond){
  console.log("Welcome Spy!");
  
}else{
   console.log("Nothing to show");
   
}

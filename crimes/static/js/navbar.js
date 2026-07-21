const currentDate=document.getElementById("currentDate");

const date=new Date();

currentDate.innerHTML=date.toDateString();

const toggle=document.getElementById("theme-toggle");

toggle.addEventListener("click",()=>{

document.documentElement.classList.toggle("dark");

});
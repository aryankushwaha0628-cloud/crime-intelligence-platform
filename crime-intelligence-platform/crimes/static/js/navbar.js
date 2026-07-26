const currentDate=document.getElementById("currentDate");

const date=new Date();

currentDate.innerHTML=date.toLocaleString('en-US', { 
    month: 'short', 
    day: 'numeric', 
    year: 'numeric', 
    hour: 'numeric', 
    minute: '2-digit',
    hour12: true
});

const toggle=document.getElementById("theme-toggle");

toggle.addEventListener("click",()=>{

document.documentElement.classList.toggle("dark");

});
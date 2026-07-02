const input = document.getElementById("item");
const list = document.getElementById("list");

document.getElementById("addbtn").addEventListener("click",() => {
    if(input.value.trim()== "") return;
    
    const li = document.createElement("li");
    li.textcontext = input.value;

    list.appendChild(li);
    input.value = "";
});
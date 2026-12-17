let names = ["Gaurav", "Kajal", "Maithili", "Anushka", "Vishwas"];
function displayNames() {

    let list = document.getElementById("nameList");

    list.innerHTML = "";

    names.forEach(function(name) {

        let div = document.createElement("div");

        div.innerText = name;

        div.className = "name";

        list.appendChild(div);

    });

}
function addName() {

    let name = document.getElementById("nameInput").value.trim();

    if (name === "") {
        alert("Please enter a name");
        return;
    }

    names.push(name);

    document.getElementById("nameInput").value = "";

    displayNames();

}
function sortNames() {

    names.sort();

    displayNames();

}
function resetNames() {

    names = [];

    document.getElementById("nameList").innerHTML = "";

    document.getElementById("nameInput").value = "";

}
displayNames();

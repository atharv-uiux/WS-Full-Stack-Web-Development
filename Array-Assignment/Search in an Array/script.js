let names = ["Audi", "BMW", "Tata", "Honda", "Toyota"];
let arrayList = document.getElementById("arrayList");
let result = document.getElementById("result");
function displayArray(foundName = "") {
    arrayList.innerHTML = "";

    names.forEach(function(name) {

        let span = document.createElement("span");

        span.innerText = name;
        span.className = "item";

        if (name.toLowerCase() === foundName.toLowerCase() && foundName !== "") {
            span.classList.add("highlight");
        }

        arrayList.appendChild(span);

    });
}
function searchArray() {

    let searchValue = document.getElementById("searchInput").value.trim();

    let found = names.find(function(name) {
        return name.toLowerCase() === searchValue.toLowerCase();
    });

    if (found) {

        displayArray(found);

        result.innerHTML = "Found: " + found;

    } else {

        displayArray();

        result.innerHTML = "No matches found";

    }

}

displayArray();

let numbers = [];

// Add Number
function addNumber() {

    let num = document.getElementById("numberInput").value;

    if (num === "") {
        alert("Please enter a number");
        return;
    }

    numbers.push(Number(num));

    document.getElementById("numberInput").value = "";

    displayArray();

}

// Display Original Array
function displayArray() {

    document.getElementById("original").innerHTML = numbers.join(" , ");

}

// Show Even Numbers
function showEven() {

    let even = numbers.filter(function(num) {
        return num % 2 === 0;
    });

    document.getElementById("evenResult").innerHTML = even.join(" , ");

}

// Show Odd Numbers
function showOdd() {

    let odd = numbers.filter(function(num) {
        return num % 2 !== 0;
    });

    document.getElementById("oddResult").innerHTML = odd.join(" , ");

}

// Clear All
function clearAll() {

    numbers = [];

    document.getElementById("original").innerHTML = "";
    document.getElementById("evenResult").innerHTML = "";
    document.getElementById("oddResult").innerHTML = "";

}

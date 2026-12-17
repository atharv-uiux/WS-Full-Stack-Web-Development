let marks = [];
function addMarks() {
    let mark = Number(document.getElementById("marks").value);

    if (document.getElementById("marks").value !== "") {
        marks.push(mark);
        document.getElementById("marks").value = "";
    }
}
function calculate() {
    if (marks.length === 0) {
        return;
    }

    let total = 0;

    for (let i = 0; i < marks.length; i++) {
        total += marks[i];
    }

    let average = total / marks.length;
    let highest = Math.max(...marks);
    let lowest = Math.min(...marks);

    document.getElementById("result").innerHTML =
        "Total Marks: " + total + "<br>" +
        "Average Marks: " + average.toFixed(2) + "<br>" +
        "Highest Mark: " + highest + "<br>" +
        "Lowest Mark: " + lowest;
}

function reset() {
    marks = [];
    document.getElementById("marks").value = "";
    document.getElementById("result").innerHTML = "";
}
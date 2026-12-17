let tasks = [];

function addTask() {
    let input = document.getElementById("taskInput");
    let task = input.value;

    if (task === "") {
        return;
    }

    tasks.push(task);
    displayTasks();

    input.value = "";
}

function displayTasks() {
    let list = document.getElementById("taskList");

    list.innerHTML = "";

    tasks.forEach(function(task, index) {
        let li = document.createElement("li");

        li.innerHTML = task +
            ' <button onclick="deleteTask(' + index + ')">Delete</button>';

        list.appendChild(li);
    });
}

function deleteTask(index) {
    tasks.splice(index, 1);
    displayTasks();
}

function clearAll() {
    tasks = [];
    displayTasks();
}

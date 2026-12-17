function printZigZag(n) {
    let pattern = [
        "  *   *",
        " * *  * *",
        "* * * * *",
        "*  **   *",
        "    *"
    ];
    for (let i = 0; i < n; i++) {
        console.log(pattern[i]);
    }
}
printZigZag(5);
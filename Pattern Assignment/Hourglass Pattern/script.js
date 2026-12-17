function printHourglass(n) {
    for (let i = 0; i < n; i++) {
        console.log(" ".repeat(i) + "*".repeat(2 * (n - i) - 1));
    }
    for (let i = n - 2; i >= 0; i--) {
        console.log(" ".repeat(i) + "*".repeat(2 * (n - i) - 1));
    }
}
printHourglass(4);
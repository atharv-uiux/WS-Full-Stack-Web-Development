let n = Number(prompt("Enter number"));
for (let i = 1; i <= n; i++) {
    let s = "";
    for (let j = 1; j <= i; j++) {
        s = s + j;
    }
    console.log(s);
}
for (let i = n; i >= 1; i--) {
    let s = "";
    for (let j = 1; j <= i; j++) {
        s = s + j;
    }
    console.log(s);
}

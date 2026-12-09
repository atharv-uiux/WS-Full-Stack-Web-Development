let n = Number(prompt("Enter number"));

console.log("Enter number:", n);

if (n > 0)
    console.log("Positive");
else if (n < 0)
    console.log("Negative");
else
    console.log("Zero");

if (n % 2 == 0)
    console.log("Even");
else
    console.log("Odd");

if (n % 3 == 0 && n % 5 == 0)
    console.log("Divisible by 3 and 5");
else
    console.log("Not Divisible");

let a = Math.abs(n);

if (a >= 10 && a <= 99)
    console.log("Two Digit");
else if (a >= 100 && a <= 999)
    console.log("Three Digit");
else
    console.log("Other Number");

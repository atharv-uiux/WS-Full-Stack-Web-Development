let u = Number(prompt("Enter units"));
let b = 0;

if (u <= 100)
    b = u * 2;
else if (u <= 200)
    b = 200 + (u - 100) * 3;
else
    b = 500 + (u - 200) * 5;

let s = 0;
if (b > 1000)
    s = b * 5 / 100;

console.log("Bill:", b);
console.log("Surcharge:", s);
console.log("Final Bill:", b + s);

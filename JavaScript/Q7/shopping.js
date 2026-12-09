let name = prompt("Enter name");
console.log("Enter name:", name);

let n = Number(prompt("Enter number of products"));
console.log("Number of products:", n);

let total = 0, qty = 0;

for (let i = 1; i <= n; i++) {
    console.log("Product " + i);

    let p = Number(prompt("Enter price"));
    console.log("Price:", p);

    let q = Number(prompt("Enter quantity"));
    console.log("Quantity:", q);

    total = total + p * q;
    qty = qty + q;
}

let d = 0;

if (total >= 10000)
    d = total * 15 / 100;
else if (total >= 5000)
    d = total * 10 / 100;
else if (total >= 1000)
    d = total * 5 / 100;

let extra = 0;

if (qty > 5)
    extra = 100;

let final = total - d - extra;

console.log("Customer:", name);
console.log("Total:", total);
console.log("Quantity:", qty);
console.log("Discount:", d);
console.log("Extra:", extra);
console.log("Final Bill:", final);

if (final > 10000)
    console.log("Premium Customer");
else
    console.log("Normal Customer");

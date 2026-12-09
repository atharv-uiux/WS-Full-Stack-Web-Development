let totalAmount = parseFloat(prompt("Enter total amount: "));

if (totalAmount > 100) {
    totalAmount -= totalAmount * 0.1; // Applying 10% discount
}

console.log("Discounted total:", totalAmount);
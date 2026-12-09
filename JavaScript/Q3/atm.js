let balance = 10000;
let ch;

do {
    ch = Number(prompt("1.Balance 2.Deposit 3.Withdraw 4.Exit"));

    if (ch == 1) {
        console.log("Balance:", balance);
    }
    else if (ch == 2) {
        let a = Number(prompt("Enter amount"));
        if (a > 0) {
            balance = balance + a;
            console.log("Deposit Success");
        }
        else console.log("Invalid Amount");
    }
    else if (ch == 3) {
        let a = Number(prompt("Enter amount"));
        if (a > 0 && a <= balance && a % 100 == 0) {
            balance = balance - a;
            console.log("Withdraw Success");
        }
        else console.log("Invalid Amount");
    }
    else if (ch == 4)
        console.log("Thank You");
    else
        console.log("Wrong Choice");

} while (ch != 4);

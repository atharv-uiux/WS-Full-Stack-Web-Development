let name = prompt("Enter username");
console.log("Enter username:", name);

let digit = false;
for (let i = 0; i < name.length; i++) {
    if (name[i] >= "0" && name[i] <= "9")
        digit = true;
}

if (name.length < 5)
    console.log("Invalid Username");
else if (name.includes(" "))
    console.log("No Spaces");
else if (!((name[0] >= "A" && name[0] <= "Z") ||
           (name[0] >= "a" && name[0] <= "z")))
    console.log("Start with Alphabet");
else if (!digit)
    console.log("Add Number");
else if (name[name.length - 1] >= "0" &&
         name[name.length - 1] <= "9")
    console.log("Do not end with number");
else
    console.log("Valid Username");

let str = prompt("Enter sentence");
let v = 0, c = 0, s = 0, count = 0;
for (let i = 0; i < str.length; i++) {
    let ch = str[i].toLowerCase();
    if (ch == " ")
        s++;
    else {
        count++;
        if ("aeiou".includes(ch))
            v++;
        else if (ch >= "a" && ch <= "z")
            c++;
    }
}
console.log("Characters:", count);
console.log("Vowels:", v);
console.log("Consonants:", c);
console.log("Spaces:", s);
let rev = "";
for (let i = str.length - 1; i >= 0; i--)
    rev = rev + str[i];
console.log("Reverse:", rev);
let words = str.split(" ");
let max = "";
for (let i = 0; i < words.length; i++) {
    if (words[i].length > max.length)
        max = words[i];
}
console.log("Longest Word:", max);
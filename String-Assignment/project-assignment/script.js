// Get Input Value
function getText() {
    return document.getElementById("inputpara").value;
}

// Display Result
function showResult(value) {
    document.getElementById("output").innerText = value;
}

// Check Input
function checkInput() {
    if (getText().trim() === "") {
        showResult("Please enter paragraph first!");
        return false;
    }
    return true;
}

// 1. Capitalize
function capitalize() {
    if (!checkInput()) return;

    let str = getText();

    let result = str.charAt(0).toUpperCase() + str.slice(1);

    showResult(result);
}

// 2. Convert to Small Case
function smallCase() {
    if (!checkInput()) return;

    let str = getText();

    showResult(str.toLowerCase());
}

// 3. Title Case
function titleCase() {
    if (!checkInput()) return;

    let str = getText();

    let result = str.toLowerCase().replace(/\b\w/g, function(ch) {
        return ch.toUpperCase();
    });

    showResult(result);
}

// 4. Count Spaces
function countSpaces() {
    if (!checkInput()) return;

    let str = getText();
    let count = 0;

    for (let i = 0; i < str.length; i++) {
        if (str[i] === " ") {
            count++;
        }
    }

    showResult("Total Spaces: " + count);
}

// 5. Replace Spaces with Hyphen
function replaceSpaces() {
    if (!checkInput()) return;

    let str = getText();

    let result = str.replace(/ /g, "-");

    showResult(result);
}

// 6. Count Lines
function countLines() {
    if (!checkInput()) return;

    let str = getText();

    let result = str.split(/\r\n|\r|\n/).length;

    showResult("Total Lines: " + result);
}

// 7. Count Vowels
function countVowels() {
    if (!checkInput()) return;

    let str = getText();
    let count = 0;

    for (let i = 0; i < str.length; i++) {
        if ("aeiouAEIOU".includes(str[i])) {
            count++;
        }
    }

    showResult("Total Vowels: " + count);
}

// 8. Count Consonants
function countConsonants() {
    if (!checkInput()) return;

    let str = getText();
    let count = 0;

    for (let i = 0; i < str.length; i++) {
        if (/[a-z]/i.test(str[i]) &&
            !"aeiouAEIOU".includes(str[i])) {
            count++;
        }
    }

    showResult("Total Consonants: " + count);
}

// 9. Reverse String
function reverseString() {
    if (!checkInput()) return;

    let str = getText();

    let result = str.split("").reverse().join("");

    showResult(result);
}

// 10. Check Palindrome
function checkPalindrome() {
    if (!checkInput()) return;

    let str = getText();

    let clean = str.toLowerCase().replace(/[^a-z0-9]/g, "");

    let reverse = clean.split("").reverse().join("");

    if (clean.length > 0 && clean === reverse) {
        showResult("Yes! It is Palindrome");
    } else {
        showResult("No! It is Not Palindrome");
    }
}

// 11. Sort String (Words)
function sortWords() {
    if (!checkInput()) return;

    let str = getText().trim();

    let result = str.split(/\s+/).sort(function(a, b) {
        return a.toLowerCase().localeCompare(b.toLowerCase());
    }).join(" ");

    showResult(result);
}

// 12. Reverse Sentence but Keep Words Same
function reverseWords() {
    if (!checkInput()) return;

    let str = getText().trim();

    let result = str.split(/\s+/).reverse().join(" ");

    showResult(result);
}

// 13. Extract First Word
function firstWord() {
    if (!checkInput()) return;

    let str = getText().trim();

    let result = str.split(/\s+/)[0];

    showResult("First Word: " + result);
}

// 14. Clear
function clearAll() {
    document.getElementById("inputpara").value = "";

    showResult("");
}

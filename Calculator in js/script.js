const d = document.getElementById("display");
let done = false;
window.onload = () => d.focus();
function add(v) { if (done && !"+-*/".includes(v)) d.value = ""; done = false; d.value += v; d.focus(); }
function clr() { d.value = ""; done = false; d.focus(); }
function solve() {
  if (!d.value.trim()) return;
  try { d.value = Function("return " + d.value)(); done = true; } catch { d.value = "Error"; done = true; }
}
d.onkeydown = (e) => {
  if (e.key === "Enter") { e.preventDefault(); solve(); }
  else if (e.key === "Escape") clr();
  else if (done && /^[0-9.]$/.test(e.key)) { d.value = ""; done = false; }
};
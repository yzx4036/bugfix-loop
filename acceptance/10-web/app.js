let count = 0;
const label = document.getElementById("count");
document.getElementById("inc").addEventListener("click", () => {
  count += 2; // BUG: one click must increment by one
  label.textContent = String(count);
});

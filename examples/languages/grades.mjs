const grades = [5, 4, 5, 3, 5];
let count = 0;
for (const grade of grades) {
  if (grade === 5) {
    count += 1;
  }
}
console.log("Пятёрок:", count);

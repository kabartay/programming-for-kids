fn main() {
    let grades = [5, 4, 5, 3, 5];
    let mut count = 0;
    for grade in grades {
        if grade == 5 {
            count += 1;
        }
    }
    println!("Пятёрок: {}", count);
}

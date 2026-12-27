#include <iostream>
#include <vector>

int main() {
    std::vector<int> grades = {5, 4, 5, 3, 5};
    int count = 0;
    for (int grade : grades) {
        if (grade == 5) {
            count += 1;
        }
    }
    std::cout << "Пятёрок: " << count << "\n";
}

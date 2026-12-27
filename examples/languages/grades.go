package main

import "fmt"

func main() {
	grades := []int{5, 4, 5, 3, 5}
	count := 0
	for _, grade := range grades {
		if grade == 5 {
			count++
		}
	}
	fmt.Println("Пятёрок:", count)
}

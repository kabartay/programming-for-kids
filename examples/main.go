package main

import (
	"fmt"
	"log"
	"net/http"
)

func handler(w http.ResponseWriter, r *http.Request) {
	fmt.Fprintf(w, "Привет с сервера!")
}

func main() {
	http.HandleFunc("/hello", handler)
	fmt.Println("Сервер запущен: http://localhost:8080/hello")
	log.Fatal(http.ListenAndServe(":8080", nil))
}

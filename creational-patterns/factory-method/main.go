package main

import "fmt"

func main() {
	ak, _ := getGun("ak47")
	musket, _ := getGun("musket")

	printDetails(ak)
	printDetails(musket)
}

func printDetails(gun IGun) {
	fmt.Printf("Gun: %s \n", gun.getName())
	fmt.Printf("Gun: %d \n", gun.getPower())

}

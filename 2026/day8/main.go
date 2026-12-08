package main

import (
	"os"
	"strconv"
	"strings"
)

func main() {
	data, err := os.ReadFile("input.txt")
	if err != nil {
		panic(err)
	}

	lines := strings.Split(string(data), "\n")
	seedParts := strings.Split(lines[0], " ")
	seed := seedParts[len(seedParts)-1]
	passwdStartParts := strings.Split(lines[1], " ")
	passwdStart, _ := strconv.Atoi(passwdStartParts[len(passwdStartParts)-1])
	passwdLenParts := strings.Split(lines[2], " ")
	passwdLen, _ := strconv.Atoi(passwdLenParts[len(passwdLenParts)-1])

	passwdEnd := passwdStart + passwdLen
	for {

	}
}

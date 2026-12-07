package main

import (
	"os"
	"strconv"
	"strings"
)

func backup() {
	maxLights := 10000
	graph := make([][]int, maxLights)
	for row := range maxLights {
		graph[row] = make([]int, maxLights)
	}

	grid := make([][]int, maxLights)
	for row := range maxLights {
		grid[row] = make([]int, maxLights)
	}

	input, err := os.ReadFile("input.txt")
	if err != nil {
		panic("Não leu o arquivo!")
	}

	input_str := string(input)

	for line := range strings.SplitSeq(input_str, "\n") {
		parts := strings.Split(line, "-")
		baseLight, err := strconv.Atoi(parts[0])
		if err != nil {
			panic("Não converteu string pra int")
		}
		for otherLight := range strings.SplitSeq(parts[1], ",") {
			otherLightInt, err := strconv.Atoi(otherLight)
			if err != nil {
				panic("NÃO CONVERTEU STRING PRA INT")
			}
			graph[baseLight][otherLightInt] = 1

		}
	}
}

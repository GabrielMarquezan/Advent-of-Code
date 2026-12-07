package main

import (
	"os"
	"strconv"
	"strings"
)

func main() {
	graph := make(map[int]map[int]bool)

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

		if graph[baseLight] == nil {
			graph[baseLight] = make(map[int]bool)
		}

		for otherLight := range strings.SplitSeq(parts[1], ",") {
			otherLightInt, err := strconv.Atoi(otherLight)
			if err != nil {
				panic("NÃO CONVERTEU STRING PRA INT")
			}

			if graph[otherLightInt] == nil {
				graph[otherLightInt] = make(map[int]bool)
			}

			graph[baseLight][otherLightInt] = true
			graph[otherLightInt][baseLight] = true
		}
	}

	corners := []int{}
	sides := []int{}
	inner := []int{}
	for light, connections := range graph {
		print(light, "->")

		if len(connections) == 2 {
			corners = append(corners, light)
		} else if len(connections) == 3 {
			sides = append(sides, light)
		} else {
			inner = append(inner, light)
		}

		for neighbour := range connections {
			print(neighbour, " ")
		}

		println()


	}
}

func build_sides(corners []int, sides int[]) {

}

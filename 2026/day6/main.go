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

	corners := map[int]bool{}
	sides := map[int]bool{}
	inner := map[int]bool{}
	for light, connections := range graph {
		if len(connections) == 2 {
			corners[light] = false
		} else if len(connections) == 3 {
			sides[light] = false
		} else {
			inner[light] = false
		}
	}

	buildAllSides(corners, sides, graph)
}

func isAvailable(value int, options map[int]bool) bool {
	available, exists := options[value]
	if !exists {
		return false
	}

	return available
}

func isInSlice(value int, slice []int) bool {
	for _, sliceElement := range slice {
		if sliceElement == value {
			return true
		}
	}

	return false
}

func buildSide(mainCorner int, corners map[int]bool, sides map[int]bool, graph map[int]map[int]bool) []int {
	currentNode := mainCorner
	side := []int{currentNode}
	finishedSide := false
	for {
		if finishedSide {
			break
		}

		for connection := range graph[currentNode] {
			if isAvailable(connection, sides) && !isInSlice(connection, side) {
				side = append(side, connection)
				sides[connection] = false
				currentNode = connection
				break
			} else if isAvailable(connection, corners) && !isInSlice(connection, side) {
				side = append(side, connection)
				corners[connection] = false
				finishedSide = true
				break
			}
		}
	}

	return side
}

func buildAllSides(corners map[int]bool, sides map[int]bool, graph map[int]map[int]bool) [][]int {
	keys := make([]int, 0, len(corners))
	for k := range corners {
		keys = append(keys, k)
		print(keys[1])
	}

	firstSide := buildSide(keys[0], corners, sides, graph)

	size := len(firstSide)
	println(firstSide[size-1])
	grid := make([][]int, size+1)
	for line := range size {
		grid[line] = make([]int, size+1)
	}

	secondSide := buildSide(firstSide[size-1], corners, sides, graph)
	println(secondSide[size-1])

	thirdSide := buildSide(secondSide[size-1], corners, sides, graph)
	println(thirdSide[size-1])

	fourthSide := buildSide(thirdSide[size-1], corners, sides, graph)
	println(fourthSide[size-1])

	/*for i := range size {
	grid[0][i] = firstSide[i]
	grid[1][i] = secondSide[i]
	grid[2][i] = thirdSide[i]
	grid[3][i] = fourthSide[i]
	}*/

	return grid
}

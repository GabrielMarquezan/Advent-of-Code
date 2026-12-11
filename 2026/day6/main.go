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
		if len(parts) == 0 || (len(parts) == 1 && parts[0] == "") {
			continue
		}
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
			corners[light] = true
		} else if len(connections) == 3 {
			sides[light] = true
		} else {
			inner[light] = true
		}
	}

	println("Building sides")
	grid, numLines, numColumns := buildAllSides(corners, sides, graph)

	println("FIlling inner sides")
	grid = fillInnerGrid(inner, graph, grid, numLines, numColumns)

	for _ = range 2 {
		for direction := range 3 {
			var coordinates1 []int
			var coordinates2 []int
			var coordinates3 []int

			for line := range numLines {
				for column := range numColumns {
					if grid[line][column] == 1 {
						coordinates1 = []int{line, column}
					} else if grid[line][column] == 2 {
						coordinates2 = []int{line, column}
					} else if grid[line][column] == 3 {
						coordinates3 = []int{line, column}
					}
				}
			}

			diffCoordinates1 := []int{47 - coordinates1[0], 30 - coordinates1[1]}

			diff1to2 := []int{coordinates1[0] - coordinates2[0], coordinates1[1] - coordinates2[1]}
			diff1to3 := []int{coordinates1[0] - coordinates3[0], coordinates1[1] - coordinates3[1]}
			diff2to3 := []int{coordinates2[0] - coordinates3[0], coordinates2[1] - coordinates3[1]}

			if diff1to2[0] == 18 && diff1to2[1] == -29 && diff1to3[0] == -9 && diff1to3[1] == -5 && diff2to3[0] == -27 && diff2to3[1] == 24 {
				for line := range numLines {
					for column := range numColumns {
						if grid[line][column] == 2026 {
							println("POSIÇÃO 2026:", line+diffCoordinates1[0], column+diffCoordinates1[1])
						}
					}
				}
				break
			}
			println(diff1to2[0], diff1to2[1])
			println(diff1to3[0], diff1to3[1])
			println(diff2to3[0], diff2to3[1])
			grid = rotateGrid(grid, direction+1)
			println("Rotated grid")
		}
		grid = mirrorGrid(grid)
	}

	//middleLine := int(numLines / 2)
	//middleColumn := int(numColumns / 2)

	//println("MEIO É:", grid[middleLine][middleColumn])
}

func mirrorGrid(grid [][]int) [][]int {
	numLines := len(grid)
	numColumns := len(grid[0])

	newGrid := make([][]int, numLines)
	for newLine := range numLines {
		newGrid[newLine] = make([]int, numColumns)
	}

	for line := range numLines {
		for column := range numColumns {
			newGrid[numLines-line-1][numColumns-column-1] = grid[line][column]
		}
	}

	return newGrid
}

func rotateGrid(grid [][]int, direction int) [][]int {
	numLines := len(grid)
	numColumns := len(grid[0])

	newGrid := make([][]int, numColumns)
	for newLine := range numColumns {
		newGrid[newLine] = make([]int, numLines)
	}

	for line := range numLines {
		for column := range numColumns {
			newGrid[column][numLines-line-1] = grid[line][column]
		}
	}

	return newGrid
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

func buildAllSides(corners map[int]bool, sides map[int]bool, graph map[int]map[int]bool) ([][]int, int, int) {
	keys := make([]int, 0, len(corners))
	for k := range corners {
		keys = append(keys, k)
	}

	upperSide := buildSide(keys[0], corners, sides, graph)

	numColumns := len(upperSide)

	rightSide := buildSide(upperSide[numColumns-1], corners, sides, graph)
	numLines := len(rightSide)

	grid := make([][]int, numLines)

	for line := range numLines {
		grid[line] = make([]int, numColumns)
	}

	bottomSide := buildSide(rightSide[numLines-1], corners, sides, graph)

	leftSide := buildSide(bottomSide[numColumns-1], corners, sides, graph)

	for i := range numLines {
		grid[i][numColumns-1] = rightSide[i]
		grid[numLines-i-1][0] = leftSide[i]
	}

	for i := range numColumns {
		grid[0][i] = upperSide[i]
		grid[numLines-1][numColumns-i-1] = bottomSide[i]
	}

	return grid, numLines, numColumns
}

func findCommonConnection(a int, b int, graph map[int]map[int]bool, inner map[int]bool) int {
	for connectionA := range graph[a] {
		if !isAvailable(connectionA, inner) {
			continue
		}

		for connectionB := range graph[b] {
			if !isAvailable(connectionB, inner) {
				continue
			}

			if connectionA == connectionB {
				return connectionA
			}
		}
	}

	return -1
}

func fillInnerGrid(inner map[int]bool, graph map[int]map[int]bool, grid [][]int, numLines int, numColumns int) [][]int {
	for line := range numLines - 1 {
		if line == 0 {
			continue
		}

		for column := range numColumns - 1 {
			if column == 0 {
				continue
			}

			leftRef := grid[line][column-1]
			upperRef := grid[line-1][column]

			commonConn := findCommonConnection(leftRef, upperRef, graph, inner)
			if commonConn == -1 {
				panic("erro")
			}

			grid[line][column] = commonConn
			inner[commonConn] = false
		}
	}

	return grid
}

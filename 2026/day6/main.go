package main

import (
	"os"
	"strings"
)

type Frame struct {
	Applied bool
	Grid    [5][5]string
}

func main() {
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

	frames := []Frame{}

	for line := range strings.SplitSeq(input_str, "\n") {
		parts := strings.Split(line, "-")
		baseLight := parts[0]

		frameGrid := [5][5]string{}
		for row := range 5 {
			frameGrid[row] = [5]string{}
		}

		frameGrid[2][2] = baseLight

		for otherLight := range strings.SplitSeq(parts[1], ",") {
			if frameGrid[2][0] == "" {
				frameGrid[2][1] = "-"
				frameGrid[2][0] = otherLight
			} else if frameGrid[0][2] == "" {
				frameGrid[1][2] = "|"
				frameGrid[0][2] = otherLight
			} else if frameGrid[2][4] == "" {
				frameGrid[2][3] = "-"
				frameGrid[2][4] = otherLight
			} else if frameGrid[4][2] == "" {
				frameGrid[3][2] = "|"
				frameGrid[4][2] = otherLight
			} else {
				panic("INVALID ENTRY!")
			}
		}

		newFrame := Frame{Grid: frameGrid, Applied: false}
		frames = append(frames, newFrame)
	}

	allFramesApplied := false
	for {
		if allFramesApplied {
			break
		}

		for 
	}
}

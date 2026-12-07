package main

import (
	"os"
	"strings"
)

type Frame struct {
	Applied bool
	Grid    [][]string
}

func (f Frame) searchInGrid(light string) (int, int) {
	for lineIdx := range len(f.Grid) {
		for columnIdx := range len(f.Grid[lineIdx]) {
			if f.Grid[lineIdx][columnIdx] == light {
				return lineIdx, columnIdx
			}
		}
	}

	return -1, -1
}

func backup() {
	maxLights := 30
	grid := make([][]string, maxLights)
	for row := range maxLights {
		grid[row] = make([]string, maxLights)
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

		frameGrid := make([][]string, 5)
		for row := range 5 {
			frameGrid[row] = make([]string, 5)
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
	isFirst := true
	for {
		if allFramesApplied {
			break
		}

		for frameIdx := range len(frames) {
			baseFrame := frames[frameIdx]
			if isFirst {
				isFirst = false
				for line := range 5 {
					for column := range 5 {
						print(baseFrame.Grid[line][column])
						grid[10+line][10+column] = baseFrame.Grid[line][column]
					}
				}
			}
		}
	}
}

from_red=("o" "y" "g" "b" "v" "r")
from_orange=("y"  "g" "b" "v" "r" "o")
from_yellow=("g" "b" "v" "r" "o" "y")
from_green=("b" "v" "r" "o" "y" "g")
from_blue=("v" "r" "o" "y" "g" "b")
from_violet=("r" "o" "y" "g" "b" "v")

calculate_distance() {
    local current_color=$1
    local next_color=$2
    local array_to_use=""

    case $current_color in
        "r")
            array_to_use=("${from_red[@]}")
            ;;
        "o")
            array_to_use=("${from_orange[@]}")
            ;;
        "y")
            array_to_use=("${from_yellow[@]}")
            ;;
        "g")
            array_to_use=("${from_green[@]}")
            ;;
        "b")
            array_to_use=("${from_blue[@]}")
            ;;
        "v")
            array_to_use=("${from_violet[@]}")
            ;;
    esac

    for((i=0;i<${#array_to_use[@]};i++)); do
        if [[ ${array_to_use[$i]} == $next_color ]]; then
            echo $((i + 1))
            break
        fi
    done
}


colors=("r" "o" "y" "g" "b" "v")

declare -A distances

for outer_color in "${colors[@]}"; do
    for inner_color in "${colors[@]}"; do
        distances["$outer_color,$inner_color"]=$(calculate_distance $outer_color $inner_color)
    done
done

line=$(cat input.txt)

total_distance=0
current_color="r"
for((i=0;i<${#line};i++)); do
    next_color=${line:i:1}

    if [[ $next_color != $current_color ]]; then
        for((j=$i;j<${#line};j++)); do
            maybe_next_color=${line:j:1}
            if [[ distances["$current_color,$maybe_next_color"] -gt distances["$current_color,$next_color"] ]]; then
                line="${line:0:j}${next_color}${line:j+1}"
                next_color=$maybe_next_color
            fi
        done
    fi

    distance=distances["$current_color,$next_color"]
    current_color=$next_color

    ((total_distance += $distance))
done

echo $total_distance

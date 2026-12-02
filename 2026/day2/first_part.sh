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

file="input.txt"
current_color="r"
total_distance=0
while read -r line; do
    for((i=0;i<${#line};i++)); do
        echo $current_color
        next_color=${line:i:1}
        echo $next_color
        distance=$(calculate_distance $current_color $next_color)
        current_color=$next_color

        ((total_distance += $distance))
    done
done <$file
echo "TOTAL DISTANCE $total_distance"

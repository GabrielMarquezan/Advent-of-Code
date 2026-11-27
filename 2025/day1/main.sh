#!/bin/bash

current_number=50
password=0

mapfile -t MOVES < moves.txt 

for move in "${MOVES[@]}"; do
    echo "$current_number"
    if [[  $current_number -eq 0  ]]; then
        ((password += 1))
    fi

    direction=${move:0:1}
    distance=${move:1}
    
    if [[ $direction == "L" ]]; then
        result=$(($current_number - $distance))
        if [[ result -lt 0 ]]; then
            current_number=$((100 + $result))
            continue
        fi
        current_number=$result
    elif [[ $direction == "R" ]]; then 
        result=$(($current_number + $distance))
        if [[ result -gt 99 ]]; then
            current_number=$((0 + $(($current_number + $distance - 100))))
            continue
        fi
        current_number=$result
    fi
done

echo "THE PASSWORD IS $password"
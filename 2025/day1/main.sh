#!/bin/bash

move_left() {
    local -n number_ref=$1
    local distance=$2
    local -n password_ref=$3
    local initial_number=$number_ref

    result=$(($number_ref - $distance))
    
    if [[ $result -lt 0 ]]; then
        number_ref=$((100 + $result))

        if [[ $number_ref -ne 0 && $initial_number -ne 0 ]]; then
            ((password_ref += 1))
        fi

        return 0
    fi
    number_ref=$result
}

move_right() {
    local -n number_ref=$1
    local distance=$2
    local -n password_ref=$3
    local initial_number=$number_ref

    result=$(($number_ref + $distance))
    
    if [[ $result -gt 99 ]]; then
        number_ref=$(($result - 100))

        if [[ $number_ref -ne 0 && $initial_number -ne 0 ]]; then
            ((password_ref += 1))
        fi

        return 0
    fi
    number_ref=$result
}

current_number=50
password=0

mapfile -t MOVES < moves.txt 

for move in "${MOVES[@]}"; do
    if [[  $current_number -eq 0  ]]; then
        ((password += 1))
    fi

    direction=${move:0:1}
    distance=${move:1}
    
    while [[ $distance -ge 100 ]]; do
        ((distance -= 100))
        ((password += 1))
    done
    
    if [[ $direction == "L" ]]; then
        move_left current_number $distance password
    elif [[ $direction == "R" ]]; then 
        move_right current_number $distance password
    fi
done

echo "THE PASSWORD IS $password"
#!/bin/bash

mapfile -t IDS < input.txt

declare -A counter_dict


for id in "${IDS[@]}"; do
    if [[ -v counter_dict[$id] ]]; then
        ((counter_dict[$id] += 1))
    else
        counter_dict[$id]=1
    fi
done

lowest1=0
lowest2=0
lowest3=0

for key in ${!counter_dict[@]}; do
    value=${counter_dict[$key]}
    echo $key $value
    
    if [[ $value -lt counter_dict[$lowest1] || $lowest1 -eq 0 ]]; then
        lowest3=$lowest2
        lowest2=$lowest1
        lowest1=$key
    elif [[ $value -lt counter_dict[$lowest2] || $lowest2 -eq 0 ]]; then
        lowest3=$lowest2
        lowest2=$key
    elif [[ $value -lt counter_dict[$lowest3] || $lowest3 -eq 0 ]]; then
        lowest3=$key
    fi
done

result=$(($lowest1 * $lowest2 * $lowest3))
echo "BIG_RESULT: $result"
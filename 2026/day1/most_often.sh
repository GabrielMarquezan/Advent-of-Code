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

highest1=0
highest2=0
highest3=0

for key in ${!counter_dict[@]}; do
    value=${counter_dict[$key]}
    echo $key $value
    
    if [[ $value -gt counter_dict[$highest1] || $highest1 -eq 0 ]]; then
        highest3=$highest2
        highest2=$highest1
        highest1=$key
    elif [[ $value -gt counter_dict[$highest2] || $highest2 -eq 0 ]]; then
        highest3=$highest2
        highest2=$key
    elif [[ $value -gt counter_dict[$highest3] || $highest3 -eq 0 ]]; then
        highest3=$key
    fi
done

result=$(($highest1 * $highest2 * $highest3))
echo "BIG_RESULT: $result"
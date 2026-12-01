get_key_idx_with_lowest_counter() {
    local -n high_keys_array=$1
    local -n counter_assoc_array=$2
    local lowest_key=""
    local lowest_key_idx=0

    for((key_idx=0;key_idx<3;key_idx++)); do
        key="${high_keys_array[$key_idx]}"
        if [[ $lowest_key == "" || counter_assoc_array[$key] -ge counter_assoc_array[$lowest_key] ]]; then
            continue
        fi

        lowest_key=$key
        lowest_key_idx=$key_idx
    done

    echo $lowest_key_idx
}

highest_keys=()
array_len=0

for key in "${!counter_dict[@]}"; do
    if [[ $array_len -ne 3 ]]; then
        highest_keys[$array_len]=$key
        echo "${highest_keys[@]}"
        ((array_len += 1))
        continue
    fi
    
    lowest_key_idx=$(get_key_idx_with_lowest_counter highest_keys counter_dict)



    lowest_key=${highest_keys[$lowest_key_idx]}

    if [[ counter_dict[$key] -gt counter_dict[$lowest_key] ]]; then
        echo "COUTNER KEY: ${counter_dict[$key]} | COUNTER_LOWEST: ${counter_dict[$lowest_key]}"
        highest_keys[$lowest_key_idx]=$key
    fi

    echo "${highest_keys[@]}"
done

result=1

for key in "${highest_keys[@]}"; do
    ((result *= counter_dict[$key]))
done
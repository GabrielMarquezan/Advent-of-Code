mapfile -d ',' RANGES < input.txt 

invalid_ids_sum=0

for range in "${RANGES[@]}"; do
    last_char=${range: -1}
    
    if [[ $last_char == "," ]]; then
        range=${range:0: -1}
    fi
    
    IFS='-' read -r -a range_limits <<< $range

    for ((i=range_limits[0];i<=range_limits[1];i++)); do
        size=${#i}
        half_size=$(($size / 2))
        idx_str=$i

        for ((seq_size=1;seq_size<=$half_size;seq_size++)); do
            seq=${idx_str:0:$seq_size}
            
            result=${idx_str//$seq/}
          
            if [[ $result == "" ]]; then
                ((invalid_ids_sum += $i))
                break
            fi
        done
    done
done

echo "TOTAL SUM OF INVALID INDEXES IS $invalid_ids_sum"

declare -A map

x_dim_size=0

y=0
while read -r line; do
    if [[ $x_dim_size -eq 0 ]]; then
        x_dim_size=${#line}
    fi

    for((x=0;x<$x_dim_size;x++)); do
        map[$x,$y]=${line:x:1}
    done

    ((y++))
done < input.txt

y_dim_size=$y

unset y

square_counter=0

for((y=0;y<$y_dim_size;y++)); do
    for((x=0;x<$x_dim_size;x++)); do
        if [[ "${map[$x,$y]}" == "#" ]]; then
            for((d=1;d<$x_dim_size;d++)); do
                for((rotation=0;rotation<=$((d-1));rotation++)); do
                    x2=$((x+d-rotation))
                    x3=$((x-rotation))
                    x4=$((x+d-2*rotation))

                    y2=$((y+rotation))
                    y3=$((y+d-rotation))
                    y4=$((y+d))

                    if [[ "${map[$x2,$y2]}" !=  "#" ]]; then
                        continue
                    fi

                    if [[ "${map[$x3,$y3]}" !=  "#" ]]; then
                        continue
                    fi

                    if [[ "${map[$x4,$y4]}" !=  "#" ]]; then
                        continue
                    fi

                    ((square_counter += 1))
                done
            done
        fi
    done
done

echo "NÚMERO DE QUADRADOS: $square_counter"

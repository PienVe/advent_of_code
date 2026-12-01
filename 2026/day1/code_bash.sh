#!/bin/bash

#part 1
most_common=$(cat input.txt | sort -n | uniq -c | sort -nr | head -n 3 | awk '{print $2}' | tr '\n' ' ')
multiply=$(echo "$most_common" | awk '{print $1 * $2 * $3}')
echo "$most_common"
echo "$multiply"

#part 2
least_common=$(cat input.txt | sort -n | uniq -c | sort | head -n 3 | awk '{print $2}' | tr '\n' ' ')
multiply=$(echo "$least_common" | awk '{print $1 * $2 * $3}')
echo "$least_common"
echo "$multiply"
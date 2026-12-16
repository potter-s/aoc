#!/bin/bash

BIN=(01_numbers 02_robot_part-1 03_tree_part-1 03_tree_part-2)

declare -A OUTPUT
OUTPUT["01_numbers"]=186276
OUTPUT["02_robot_part-1"]=30
OUTPUT["03_tree_part-1"]=30
OUTPUT["03_tree_part-2"]=196

declare -A INPUT
INPUT["02_robot_part-1"]=02_robot_input_part-1.txt
INPUT["03_tree_part-1"]=03_tree_input_part-1.txt
INPUT["03_tree_part-2"]=03_tree_input_part-2.txt

ERR=0

for bin in ${BIN[*]};
do
	if [[ -n ${INPUT[$bin]} ]]; then
		input=${INPUT[$bin]}
	else
		input=$(echo ${bin} | sed 's/_.*/_input/')
	fi
 	res=$(./${bin} ${input})
	if [[ ${res} != ${OUTPUT[$bin]} ]]; then
		echo Failed $bin: result ${res} but expected ${OUTPUT[$bin]}
		ERR=$((ERR+1))
	else
		echo OK $bin
	fi
done

exit ${ERR}

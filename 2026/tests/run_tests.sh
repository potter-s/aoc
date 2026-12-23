#!/bin/bash

BIN=(01_numbers 02_robot_part-1 03_tree_part-1 03_tree_part-2 11_warehouse_part-1)

declare -A OUTPUT
OUTPUT["01_numbers"]=186276
OUTPUT["02_robot_part-1"]=30
OUTPUT["03_tree_part-1"]=30
OUTPUT["03_tree_part-2"]=196
OUTPUT["04_barcode.py"]=16
OUTPUT["06_lights.py"]=16
OUTPUT["07_shovel_part-1.py"]=10185,13797
OUTPUT["08_password.py"]=dceacbed
OUTPUT["10_maze_part-1.py"]=48384
OUTPUT["11_warehouse_part-1"]=3545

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

PYTHON=(04_barcode.py 06_lights.py 07_shovel_part-1.py 08_password.py 10_maze_part-1.py)

for python in ${PYTHON[*]};
do
	if [[ -n ${INPUT[$python]} ]]; then
		input=${INPUT[$python]}
	else
		input=$(echo ${python} | sed 's/_.*/_input/')
	fi
	echo python3 ${python} ${input}
	res=$(python3 ${python} ${input})
	if [[ ${res} != ${OUTPUT[$python]} ]]; then
		echo Failed $python: result ${res} but expected ${OUTPUT[$python]}
		ERR=$((ERR+1))
	else
		echo OK $python
	fi
done

exit ${ERR}

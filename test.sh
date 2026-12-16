#!/bin/bash

ERR=0

for dir in 2026;
do
	cd ${dir}
	if ! ./tests/run_tests.sh
	then
		echo Tests for ${dir} failed
	 	ERR=$((ERR + 1))
	fi
	cd ..
done

exit ${ERR}

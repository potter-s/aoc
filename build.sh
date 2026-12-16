#!/bin/bash

for dir in 2026;
do
	cd ${dir}
	make all
	cd ..
done

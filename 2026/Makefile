.PHONY: all test

TARGETS = 01_numbers 02_robot_part-1 03_tree_part-1 03_tree_part-2 11_warehouse_part-1

$(TARGETS): %:%.c
	gcc -o $@ $< ${DEBUG}

all: $(TARGETS)

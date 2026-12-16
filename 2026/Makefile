.PHONY: all test

TARGETS = 01_numbers 02_robot_part-1 03_tree_part-1 03_tree_part-2

$(TARGETS): %:%.c
	gcc -o $@ $<

all: $(TARGETS)

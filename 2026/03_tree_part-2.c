#include<malloc.h>
#include<stdlib.h>
#include<stdio.h>
#include<string.h>

// It's not important but choosing x to be the positions within each array
#define POS(x, y) grid[(y)][(x)]

/*
 * . . . . 4 . .
 * 3 . . . . . .
 * . . . . . . .
 * . . . . . . .
 * . . . . . 2 .
 * . 1 . . . . .
 *
 * 3 4
 * 1 2
 *
 * Iterate over points 1 and 2; 2 must have a greater or equal y coordinate
 * (to allow points on the same line) but a greater x coordinate
 * (avoid points being identical).
 *
 * Check x1 in range up to (not including) the last column
 *
 * For each point, run a single loop and decompose to x and y
 * to reduce the number of loops.
 *
 * Calculate positions 3 and 4 and remove any which don't have
 * "#" in the grid or are outside of the boundaries.
 */

int main(int argc, char **argv)
{
	FILE *fp;
	int nx, ny; // dimensions
	int p1, p2; // loop over points 1 and 2
	int x1, y1, x2, y2, x3, y3, x4, y4;
	int i;
	int dx, dy; // vector of square side (1->2)
	int nsquares = 0;
	char **grid;
	size_t len;

	if (argc < 2)
		return 1;
	if (!(fp = fopen(argv[1], "r")))
		return 1;

	nx = ny = 0;
	grid = (char **)malloc(0 * sizeof(char *));
	char *str = NULL;
	len = 0;
	while ((getline(&str, &len, fp) != EOF))
	{
		if (nx == 0)
			nx = strlen(str) - 1;
		grid = (char **)realloc(grid, ++ny * sizeof(char *));
		grid[ny - 1] = strndup(str, nx);
		//str = NULL;
		//len = 0;
	}

	for (p1 = 0; p1 < nx * ny; p1++)
	{
		// If next point is on the next line, we're at the
		// last column -> skip
		if ((p1 + 1) % nx == 0)
			continue;
		x1 = p1 % nx;
		y1 = (int)(p1 / nx);
		if (POS(x1, y1) != '#')
			continue;
		// Loop ofter possible p2, starting to the right
		// of p1
		for (p2 = y1 * nx + x1 + 1; p2 < nx * ny; p2++)
		{
			x2 = p2 % nx;
			y2 = (int)(p2 / nx);
			// New row: skip to the column after x1
			// as we require 2 to be >= 1 (y) and > 1 (x)
			if (x2 == 0)
			{
				x2 = x1 + 1;
				p2 += x1 + 1;
			}
			if (POS(x2, y2) != '#')
				continue;
			// Calculate the side vector and use it
			// to get the remaining points
			dx = x2 - x1;
			dy = y2 - y1;
			x3 = x1 - dy;
			y3 = y1 + dx;
			// Out of bounds
			if (x3 < 0 || x3 >= nx || y3 < 0 || y3 >= ny)
				continue;
			if (POS(x3, y3) != '#')
				continue;
			x4 = x2 - dy;
			y4 = y2 + dx;
			if (x4 < 0 || x4 >= nx || y4 < 0 || y4 >= ny)
				continue;
			if (POS(x4, y4) != '#')
				continue;
			nsquares++;
		}
	}
	printf("%d\n", nsquares);
	free(str);
	for (i = 0; i < ny; i++)
		free(grid[i]);
	free(grid);
}

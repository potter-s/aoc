#include<malloc.h>
#include<stdlib.h>
#include<stdio.h>
#include<string.h>

#define POS(x, y) grid[y][x]

int main(int argc, char **argv)
{
	FILE *fp;
	int start;
	int nx, ny;
	char **grid;
	size_t n = 0;
	int i, j, k;
	int side;
	int boxes = 0;

	if (argc < 2)
		return 1;
	if (!(fp = fopen(argv[1], "r")))
		return 1;

	grid = (char **)malloc(0 * sizeof(char *));
	nx = ny = 0;
	char *str = NULL;
	while ((getline(&str, &n, fp) != EOF))
	{
		ny++;
		grid = (char **)realloc(grid, ny * sizeof(char *));
		if (nx == 0)
			nx = strlen(str) - 1;
		grid[ny-1] = strndup(str, nx);
	}

	for (i = 0; i < ny; i++)
		for (j = 0; j < nx; j++)
		{
			if (POS(j, i) != '#')
				continue;
			for (k = j + 1; k < nx; k++)
			{
				side = k - j;
				if (i + side < ny &&
				    POS(k, i) == '#' &&
				    POS(k, i + side) == '#' &&
				    POS(j, i) == '#' &&
				    POS(j, i + side) == '#')
				{
					boxes++;
				}
			}
		}
	printf("%d\n", boxes);
}

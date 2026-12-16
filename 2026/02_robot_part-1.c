#include<malloc.h>
#include<stdlib.h>
#include<stdio.h>

int main(int argc, char **argv)
{
	char c;
	char *prog;
	FILE *fp;
	int start;
	int idx[26];
	int pos;
	int prog_len = 0;
	int dist;
	int i, jump;
	int na = 0;

	idx['r'] = 0;
	idx['o'] = 1;
	idx['y'] = 2;
	idx['g'] = 3;
	idx['b'] = 4;
	idx['v'] = 5;

	pos = 'r';

	if (argc < 2)
		return -1;
	fp = fopen(argv[1], "r");

	prog = (char *)malloc(na * sizeof(char));
	while ((c = fgetc(fp)) != EOF)
	{
		if (++prog_len > na) {
			na += 10;
			prog = (char *)realloc(prog, na * sizeof(char));
		}
		prog[prog_len - 1] = c;

	}
	prog = (char *)realloc(prog, prog_len * sizeof(char));
	prog_len -= 1; // Null character
	dist = 0;

	for (i = 0; i < prog_len; i++)
	{
		jump = 6 + idx[prog[i]] - idx[pos];
		if (jump > 6)
			jump -= 6;
		dist += jump;
		pos = prog[i];
	}
	printf("%d\n", dist);
}

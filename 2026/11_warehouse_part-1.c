#include<malloc.h>
#include<stdlib.h>
#include<stdio.h>
#include<string.h>


int main(int argc, char **argv)
{
	long instr, cond;
	long int acc;
	char *str;
	char *p;
        size_t len;
	FILE *fp;

	str = NULL;
        len = 0;

	if (argc < 2)
	{
		printf("Usage: %s %s %s\n", argv[0], "INSTRUCTION_FILE", "STARTING_VALUE");
		return 1;
	}
	if (!(fp = fopen(argv[1], "r")))
		return 1;
	if (argc == 3)
		acc = atol(argv[2]);
	else
		acc = 2026;
	int add;

	while ((getline(&str, &len, fp) != EOF))
	{
		if (p = strstr(str, ">"))
		{
			cond = atol(p + 2);
			if (acc <= cond)
				continue;
		}
		if (p = strstr(str, "<"))
		{
			cond = atol(p + 2);
			if (acc >= cond)
				continue;
		}
		if (strncmp(str + 6, "acc", 3) == 0)
		{
			acc += atol(str + 12);
		}
		else
		{
			acc = atol(str + 6) - acc;
		}
	}

	printf("%ld\n", acc);
	free(str);
}

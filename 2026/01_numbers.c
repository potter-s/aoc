#include<malloc.h>
#include<stdlib.h>
#include<stdio.h>

/*
 * Easier but probably slower:
 *
  * cat INPUT | sort | uniq -c | sort -k1g | head -3 | \
  * perl -ane 'BEGIN { $a = 1 } $a *= $F[1]; END { print "$a\n" }'
 */

typedef struct {
	int n;
	int f;
} hist;

int sorthist(const void *p1, const void *p2)
{
	hist i1 = *(hist *)p1;
	hist i2 = *(hist *)p2;
	return i2.f - i1.f;
}

int sortint(const void *p1, const void *p2)
{
	int i1 = *(int *)p1;
	int i2 = *(int *)p2;
	return i2 - i1;
}

int main(int argc, char **argv)
{
	int *list;
	int i;
	int num;
	int list_len;
	int hist_len;
	int na;
	FILE *fp;
	hist *freqs;

	fp = fopen(argv[1], "r");
	if (argc < 2)
		return -1;

	na = 10;
	list = (int *)malloc(na * sizeof(int));
	list_len = 0;

	while(fscanf(fp, "%d", &num) != EOF) {
		if (++list_len > na) {
			// Allocate in chunks
			na += 10;
			list = (int *)realloc(list, na * sizeof(int));
		}
		list[list_len - 1] = num;

	}
	// Resize to correct length
	list = (int *)realloc(list, list_len * sizeof(int));

	// Sort input
	qsort(list, list_len, sizeof(int), sortint);

	// Calculate frequencies
	freqs = (hist *)malloc(list_len * sizeof(hist));
	freqs[0].n = list[0];
        freqs[0].f = 1;
	hist_len = 1;
	for (i = 1; i < list_len; i++) {
		if (freqs[hist_len - 1].n == list[i])
			freqs[hist_len - 1].f++;
		else
		{
			freqs[hist_len].n = list[i];
			freqs[hist_len++].f = 1;
		}
	}
	// Sort histogram
	qsort(freqs, hist_len, sizeof(hist), sorthist);

	printf("%d\n", freqs[0].n * freqs[1].n * freqs[2].n);
}

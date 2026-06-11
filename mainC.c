#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include <time.h>

typedef struct {
    long start;
    long end;
    int result;
} ThreadData;

int is_prime(long n) {
    if (n <= 1) return 0;
    if (n == 2) return 1;
    if (n % 2 == 0) return 0;

    long sqrt_n = (long)sqrt(n);

    for (long i = 3; i <= sqrt_n; i += 2) {
        if (n % i == 0) return 0;
    }
    return 1;
}

void* count_primes_in_range(void* arg) {
    ThreadData* data = (ThreadData*)arg;
    int count = 0;

    for (long num = data->start; num < data->end; num++) {
        if (is_prime(num)) {
            count++;
        }
    }

    data->result = count;
    return NULL;
}

int count_primes_single(long start, long end) {
    int count = 0;
    for (long num = start; num < end; num++) {
        if (is_prime(num)) {
            count++;
        }
    }
    return count;
}

int count_primes_multi(long start, long end, int num_threads) {

    pthread_t threads[num_threads];
    ThreadData thread_data[num_threads];

    long range_size = end - start;
    long chunk_size = range_size / num_threads;

    for (int i = 0; i < num_threads; i++) {

        thread_data[i].start = start + i * chunk_size;
        thread_data[i].end = (i == num_threads - 1) ? end : thread_data[i].start + chunk_size;
        thread_data[i].result = 0;

        pthread_create(&threads[i], NULL, count_primes_in_range, &thread_data[i]);
    }

    int total = 0;

    for (int i = 0; i < num_threads; i++) {
        pthread_join(threads[i], NULL);
        total += thread_data[i].result;
    }

    return total;
}

double now() {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec + t.tv_nsec / 1e9;
}

int main() {

    long start = 1000000;
    long end = 3000000;
    int num_threads = 8;

    printf("Counting primes between %ld and %ld\n", start, end);

    printf("Running single-threaded version...\n");

    double t1 = now();
    int single = count_primes_single(start, end);
    double t2 = now();

    printf("Single-threaded result: %d\n", single);
    printf("Single-threaded time: %.3f seconds\n", t2 - t1);

    printf("------------------------------\n");

    printf("Running multi-threaded version...\n");
    printf("Working num_threads: %d\n", num_threads);

    t1 = now();
    int multi = count_primes_multi(start, end, num_threads);
    t2 = now();

    printf("Multi-threaded result: %d\n", multi);
    printf("Multi-threaded time: %.3f seconds\n", t2 - t1);

    return 0;
}
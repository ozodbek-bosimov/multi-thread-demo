from math import isqrt
import threading
import time

def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    sqrt_n = isqrt(n)
    for i in range(3, sqrt_n + 1, 2):
        if n % i == 0:
            return False
    return True

def count_primes_in_range(start, end):
    count = 0 
    for num in range(start, end):
        if is_prime(num):
            count += 1
    return count

def count_primes_single_threaded(start, end):
    return count_primes_in_range(start, end)


def count_primes_multi_threaded(start, end, num_threads):
    range_size = end - start
    if range_size <= 0:
        return 0

    num_threads = max(1, min(num_threads, int(range_size)))
    chunk_size = range_size // num_threads

    results = [0] * num_threads
    threads = []

    def worker(thread_id, thread_start, thread_end):
        results[thread_id] = count_primes_in_range(thread_start, thread_end) 
    
    for i in range(num_threads):
        thread_start = start + i * chunk_size
        thread_end = end if i == num_threads - 1 else thread_start + chunk_size
        thread = threading.Thread(target=worker, args=(i, thread_start, thread_end)) 
        threads.append(thread)
        thread.start() 
    
    for thread in threads:
        thread.join()
    
    return sum(results)

def main():
    start = 1_000_000
    end = 3_000_000
    num_threads = 8

    print(f'Counting primes between {start} and {end} ')
    print('Running single-threaded version...')
    start_time = time.time()
    count_single = count_primes_single_threaded(start, end)
    single_threaded_time = time.time() - start_time

    print(f'Single-threaded result: {count_single}')
    print(f'Single-threaded time: {single_threaded_time:.3f} seconds')

    print('-'* 30)

    print('Running multi-threaded version...')
    print('Working num_threads:', num_threads)
    start_time = time.time()
    count_multi = count_primes_multi_threaded(start, end, num_threads)
    multi_threaded_time = time.time() - start_time

    print(f'Multi-threaded result: {count_multi}')
    print(f'Multi-threaded time: {multi_threaded_time:.3f} seconds')

if __name__ == '__main__':
    main()



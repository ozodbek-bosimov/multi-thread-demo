from math import isqrt
import time
from multiprocessing import Process, Manager, cpu_count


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


def worker(proc_id, start, end, results):
    results[proc_id] = count_primes_in_range(start, end)


def count_primes_multi_process(start, end, num_processes=None):
    if num_processes is None:
        num_processes = cpu_count()

    range_size = end - start
    if range_size <= 0:
        return 0

    num_processes = max(1, min(num_processes, int(range_size)))
    chunk_size = range_size // num_processes

    manager = Manager()
    results = manager.list([0] * num_processes)

    processes = []

    for i in range(num_processes):
        proc_start = start + i * chunk_size
        proc_end = end if i == num_processes - 1 else proc_start + chunk_size

        p = Process(target=worker, args=(i, proc_start, proc_end, results))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    return sum(results)


def main():
    start = 1_000_000
    end = 3_000_000

    print(f'Counting primes between {start} and {end}')

    print('Running single-process...')
    t = time.time()
    result = count_primes_in_range(start, end)
    print("Result:", result)
    print("Time:", time.time() - t)

    print("-" * 30)
    print('CPU Count:', cpu_count())
    num_processes = cpu_count()

    print("Running multi-process...")
    t = time.time()
    result = count_primes_multi_process(start, end, num_processes)
    print("Result:", result)
    print("Time: {:.3f} seconds".format(time.time() - t))


if __name__ == "__main__":
    main()
package main

import (
	"fmt"
	"math"
	"runtime"
	"sync"
	"time"
)

func isPrime(n int) bool {
	if n <= 1 {
		return false
	}
	if n == 2 {
		return true
	}
	if n%2 == 0 {
		return false
	}

	sqrtN := int(math.Sqrt(float64(n)))

	for i := 3; i <= sqrtN; i += 2 {
		if n%i == 0 {
			return false
		}
	}

	return true
}

func countPrimes(start, end int) int {
	count := 0
	for i := start; i < end; i++ {
		if isPrime(i) {
			count++
		}
	}
	return count
}

func main() {

	start := 1_000_000
	end := 3_000_000

	fmt.Println("Counting primes between", start, "and", end)

	//--------------------------------
	// SINGLE THREAD
	//--------------------------------

	fmt.Println("Running single-threaded version...")

	startTime := time.Now()

	single := countPrimes(start, end)

	singleTime := time.Since(startTime)

	fmt.Println("Single result:", single)
	fmt.Println("Single time:", singleTime)

	fmt.Println("--------------------------")

	//--------------------------------
	// MULTI GOROUTINE
	//--------------------------------

	numWorkers := runtime.NumCPU()

	fmt.Println("Running multi-threaded version...")
	fmt.Println("Workers:", numWorkers)

	rangeSize := end - start
	chunk := rangeSize / numWorkers

	var wg sync.WaitGroup
	results := make(chan int, numWorkers)

	startTime = time.Now()

	for i := 0; i < numWorkers; i++ {

		wg.Add(1)

		s := start + i*chunk
		e := s + chunk

		if i == numWorkers-1 {
			e = end
		}

		go func(a, b int) {
			defer wg.Done()
			results <- countPrimes(a, b)
		}(s, e)
	}

	wg.Wait()
	close(results)

	total := 0
	for r := range results {
		total += r
	}

	multiTime := time.Since(startTime)

	fmt.Println("Multi result:", total)
	fmt.Println("Multi time:", multiTime)
}
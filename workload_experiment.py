import random
import time
import platform

def benchmark_sort(workload_size, trials=3):
    times = []
    for _ in range(trials):
        # Generate unsorted random list (excluded from timing)
        data = [random.randint(1, 10_000_000) for _ in range(workload_size)]
        
        # Measure strictly the CPU sorting time
        start = time.perf_counter()
        sorted_data = sorted(data)
        end = time.perf_counter()
        
        times.append(end - start)
    return times

if __name__ == "__main__":
    # Fixed seed for reproducibility
    random.seed(42)
    
    print(f"Python Version: {platform.python_version()} | OS: {platform.system()} {platform.release()}")
    print("-" * 74)
    print(f"{'Workload Size':<15} | {'Trial 1 (s)':<11} | {'Trial 2 (s)':<11} | {'Trial 3 (s)':<11} | {'Average (s)':<11}")
    print("-" * 74)
    
    # Four workload tiers
    workloads = [10_000, 100_000, 1_000_000, 5_000_000]
    
    for size in workloads:
        t = benchmark_sort(size, trials=3)
        avg = sum(t) / len(t)
        print(f"{size:<15,} | {t[0]:<11.5f} | {t[1]:<11.5f} | {t[2]:<11.5f} | {avg:<11.5f}")

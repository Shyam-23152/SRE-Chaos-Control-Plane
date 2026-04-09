import os
import multiprocessing

def cpu_stress():
    # Idhu CPU-ah 100% busy aaki failure-ah simulate pannum
    print("Chaos Started: Stressing CPU...")
    while True:
        pass # Continuous loop to consume CPU

if __name__ == "__main__":
    # Blast Radius: 2 cores mattum stress pannu nu solrom
    processes = []
    print(f"Total CPU Cores available: {os.cpu_count()}")
    print("Starting CPU Stress on 2 cores... (Press Ctrl+C to stop)")
    for i in range(2): 
        p = multiprocessing.Process(target=cpu_stress)
        p.start()
        processes.append(p)
    
    try:
        for p in processes:
            p.join()
    except KeyboardInterrupt:
        print("\nStopping Chaos Experiment...")
        for p in processes:
            p.terminate()
            p.join()
        print("All stress processes stopped.")

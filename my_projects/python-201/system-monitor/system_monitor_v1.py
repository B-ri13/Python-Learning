# System Monitor v1
# System monitoring, external packages, and functions

import time
from datetime import timedelta
from pathlib import Path

import psutil


# Convert bytes to gibibytes
def bytes_to_gib(value: int) -> float:
    """Convert bytes to gibibytes (GiB)."""
    

    return value / (1024 ** 3)


# Collect and display system info
def show_system_status() -> None:
    """Display a snapshot of the local system's resources."""
    
    # Collect system info
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage(
        str(Path(__file__).resolve().parent)
    )
    network = psutil.net_io_counters()
    
    # Calculate system uptime
    uptime = timedelta(
        seconds=int(time.time() - psutil.boot_time())
    )
    
    # Display cpu info
    print("\n=== System Monitor V1 ===")
    
    print("\n--- CPU ---")
    print(f"CPU usage: {cpu_usage:.1f}%")
    print(f"Logical CPU cores: {psutil.cpu_count()}")
    
    # Display memory info
    print("\n--- Memory ---")
    print(f"RAM usage: {memory.percent}%")
    print(f"Total RAM: {bytes_to_gib(memory.total):.2f} GiB")
    print(f"Available RAM: {bytes_to_gib(memory.available):.2f} GiB")
    
    # Display storage info
    print("\n--- Storage ---")
    print(f"Disk usage: {disk.percent}%")
    print(f"Total space: {bytes_to_gib(disk.total):.2f} GiB")
    print(f"Free space: {bytes_to_gib(disk.free):.2f} GiB")
    
    # Display network info
    print("\n--- Network Totals ---")
    
    if network is not None:
        print(f"Data sent: {bytes_to_gib(network.bytes_sent):.2f} GiB")
        print(f"Data received: {bytes_to_gib(network.bytes_recv):.2f} GiB")
    else:
        print("Network statistics unavailable.")
        
    # Display system uptime
    print(f"\nSystem uptime: {uptime}")
    
# Create the main program loop
def main() -> None:
    """Run the monitor until the user chooses quit."""
    
    while True:
        
        # Display current system info
        show_system_status()
        
        # Ask the user to refresh or quit
        choice = input(
            "\nPress Enter to refresh or type quit: "
        ).strip().lower()
        
        # Exit the program
        if choice == "quit":
            print("System monitor closed.")
            break
        
# Run the program
if __name__ == "__main__":
    main()
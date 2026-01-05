import threading
import time
import random

# Shared buffer: 100 particle slots
buffer = [None] * 100
in_pos = 0   # Write position for producers
out_pos = 0  # Read position for consumer

# Semaphores exactly as in the diagram
s     = threading.Semaphore(0)     # S=0 : number of complete pairs ready
space = threading.Semaphore(50)    # space=50 : free pair slots
lock  = threading.Semaphore(1)     # lock=1 : mutual exclusion

def producer(producer_id):
    global in_pos
    pair_count = 0
    while True:
        # Produce a pair of entangled particles
        p1 = f"P{producer_id}-A-{pair_count}"
        p2 = f"P{producer_id}-B-{pair_count}"
        pair_count += 1

        print(f"Producer {producer_id} produced pair ({p1}, {p2})")

        # PLoop:
        space.acquire()        # wait(space)
        lock.acquire()         # wait(lock)

        # Place P1 and P2 consecutively in buffer
        buffer[in_pos] = p1
        buffer[(in_pos + 1) % 100] = p2
        in_pos = (in_pos + 2) % 100

        print(f"  → Producer {producer_id} placed {p1} and {p2} in buffer")

        s.release()            # signal(s)
        lock.release()         # signal(lock)

        # Go to PLoop (continue loop)
        time.sleep(random.uniform(0.8, 1.8))  # Simulate production time


def consumer():
    global out_pos
    pair_count = 0
    while True:
        # CLoop:
        s.acquire()            # wait(s)

        # Fetch P1 and P2 from buffer (consecutive)
        p1 = buffer[out_pos]
        p2 = buffer[(out_pos + 1) % 100]

        # Clear slots
        buffer[out_pos] = None
        buffer[(out_pos + 1) % 100] = None
        out_pos = (out_pos + 2) % 100

        print(f"Consumer fetched pair ({p1}, {p2})")

        space.release()        # signal(space)

        print(f"  → Packaged and shipped pair #{pair_count}!")
        pair_count += 1

        # Package and ship
        time.sleep(1.2)  # Simulate packaging time

        # Go to CLoop (continue)


# Start the factory
if __name__ == "__main__":
    num_producers = 3

    print("Schrödinger's Entangled Particle Factory STARTED\n")
    print("Semaphores: S=0, space=50, lock=1\n")

    # Start single consumer
    consumer_thread = threading.Thread(target=consumer, daemon=True)
    consumer_thread.start()

    # Start multiple producers
    for i in range(1, num_producers + 1):
        t = threading.Thread(target=producer, args=(i,), daemon=True)
        t.start()

    # Keep main thread alive
    try:
        while True:
            time.sleep(2)
            occupied = sum(1 for x in buffer if x is not None)
            print(f"[Status] Buffer occupancy: {occupied}/100 particles ({occupied//2} pairs)\n")
    except KeyboardInterrupt:
        print("\nFactory stopped. Quantum order preserved. ⚛️")
import time 
import threading 
import random 
from src.models import Philosopher, Fork,State
from src.strategies import NaiveStrategy

def run_simulation (strategy,n_philosopher=5, duration=15.0):

    stop_event = threading.Event()

    forks = [Fork(i) for i in range(n_philosopher)]
    philosophers = [
        Philosopher (
            pid=i,
            left_fork= forks[i],
            right_fork= forks[(i+1) % n_philosopher],
            strategy=strategy,
            stop_event=stop_event 
        )
            for i in range(n_philosopher)
    ]


    for p in philosophers : p.start()

    start = time.perf_counter()
    last_total_meals = 0
    last_changes = start
    max_wait_time = 1.0
    deadlock = False

    while time.perf_counter() - start < duration :
        time.sleep(0.1)

        now = time.perf_counter()
        total = sum(p.meals for p in philosophers)

        if total != last_total_meals:
            last_total_meals = total
            last_changes = now

        for p in philosophers:
            if (
                p.state == State.HUNGRY
                and p.hungry_since is not None
                and (now - p.hungry_since) > max_wait_time
            ):
                p.state = State.DEAD

        if now - last_changes > 1.0 and all(p.state == State.DEAD for p in philosophers):
            deadlock = True 
            break

    stop_event.set()
    end = time.perf_counter()

    print (f"Czas symulacji: {end - start:.1f}s")
    for p in philosophers:

        line = (f"F{p.pid} : posilkow:{p.meals} | sredni czas oczekiwania : {p.average_waiting_time():.2f}s "
                f"| status: {p.state.value} " )
        if p.hungry_since is not None:
            line +=  (f"| czeka: {last_changes - p.hungry_since:.1f}")
        print (line)

    print (f"Lacznie zjedzanych posilkow: {sum(p.meals for p in philosophers)}")

    if deadlock:
        print(f"Deadlock po {last_changes - start:.1f}s (po {last_total_meals} posilkach)")
    else:
        print("Brak deadlocka w tym czasie")

        
    

if __name__ == "__main__":
    run_simulation(NaiveStrategy(),duration=120.0) 
 
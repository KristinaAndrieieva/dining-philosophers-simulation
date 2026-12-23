import time 
import threading 
import random 
from src.models import Philosopher, Fork,State
from src.strategies import NaiveStrategy

def run_simulation (strategy,n_philosopher=5, duration=3.0):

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

    time.sleep(duration)
    stop_event.set()
    time.sleep(0.3)

    total_meals = 0
    for p in philosophers:
        total_meals += p.meals
        print(
            f"F{p.pid}: posilkow = {p.meals:2d} | "
            f"czas czekania = {p.waiting_time():.2f}s | "
            f"ostatni stan = {p.state.value}"
        )
    print(f"Lacznie posilkow: {total_meals}")
    

if __name__ == "__main__":
    run_simulation(NaiveStrategy(),duration=3.0) 
 
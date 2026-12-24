import time 
import random 
from src.models import Philosopher,State

class BaseStrategy:
    name = "Base"

    def runCycle (self, philosopher: Philosopher, stop_event):
        raise NotImplementedError


class NaiveStrategy :
    name = "Naive"

    def runCycle (self, philosopher: Philosopher, stop_event):

        philosopher.state = State.THINKING
        time.sleep(random.uniform(0.05, 0.5)) 

        philosopher.state = State.HUNGRY
        philosopher.hungry_since = time.perf_counter()

        philosopher.right_fork.acquire(philosopher.pid)
        time.sleep(0.6)
        philosopher.left_fork.acquire(philosopher.pid)

        philosopher.total_wait_time += time.perf_counter() - philosopher.hungry_since
        philosopher.hungry_since = None              

        philosopher.state = State.EATING
        time.sleep(random.uniform(0.1, 0.3)) 
        philosopher.meals += 1

        philosopher.right_fork.release()
        philosopher.left_fork.release()


class BackoffStrategy :
    name = "Backoff"


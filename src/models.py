import threading 
import time
from enum import Enum

class State(Enum):
    THINKING = "Mysli"
    HUNGRY = "Glodny"
    EATING = "Je"
    DEAD = "Zmarl"


class Fork:
    def __init__(self,fork_id: int):
        self.fork_id = fork_id
        self.lock = threading.Lock()
        self.holder = None

    def acquire (self, philosopher_id: int, blocking: bool = True):
        acquired = self.lock.acquire(blocking=blocking)
        if acquired: self.holder = philosopher_id
        return acquired

    def release (self):
        self.holder = None
        self.lock.release()


class Philosopher (threading.Thread):

    def __init__(self, pid: int, left_fork : Fork, right_fork: Fork,strategy, stop_event: threading.Event):
        super().__init__(daemon=True)
        
        self.pid = pid
        self.left_fork = left_fork
        self.right_fork = right_fork
        self.strategy = strategy
        self.stop_event = stop_event
        self.hungry_since = None

        
        self.state = State.THINKING
        self.meals = 0
        self.total_wait_time = 0.0

    def run (self):
        while not self.stop_event.is_set():
            self.strategy.runCycle(self, self.stop_event)

    def waiting_time(self):
        if self.hungry_since is None:
            return self.total_wait_time
        return self.total_wait_time + (time.perf_counter() - self.hungry_since)

    def average_waiting_time(self):
        return self.total_wait_time/self.meals if self.meals else 0.0
    
    
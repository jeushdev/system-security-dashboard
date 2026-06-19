from collections import deque
from typing import Any

class HistoryService:
    def __init__(self, max_length: int = 300):
        self.max_length = max_length
        self._store = {}
    
    def add(self, metric_name: str, value: Any ):
        if metric_name not in self._store.keys():
            self._store[metric_name] = deque(maxlen=self.max_length)

        self._store[metric_name].append(value)
        
    def get(self, metric_name:str):
        if metric_name not in self._store:
            return []
        else:
            return list(self._store[metric_name])
        
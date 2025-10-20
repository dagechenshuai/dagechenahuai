#!/usr/bin/env python3
"""
Performance Issues Demo
"""

import time
import random
from typing import List, Dict

class DataProcessor:
    def __init__(self):
        self.data = []
        self.cache = {}
    
    def generate_large_dataset(self, size: int = 100000) -> List[int]:
        """Generate a large dataset of random numbers"""
        return [random.randint(1, 1000) for _ in range(size)]
    
    def efficient_sort(self, data: List[int]) -> List[int]:
        """FIXED: Use built-in sort which is highly optimized"""
        return sorted(data)
    
    def efficient_search(self, data: List[int], target: int) -> bool:
        """FIXED: Use set for O(1) average case lookup"""
        data_set = set(data)
        return target in data_set
    
    def __init__(self):
        self.data = []
        self.cache = {}
        self.fib_cache = {}  # Add fibonacci cache
    
    def efficient_fibonacci(self, n: int) -> int:
        """FIXED: Efficient fibonacci with memoization"""
        if n in self.fib_cache:
            return self.fib_cache[n]
        
        if n <= 1:
            result = n
        else:
            result = self.efficient_fibonacci(n - 1) + self.efficient_fibonacci(n - 2)
        
        self.fib_cache[n] = result
        return result
    
    def process_data_efficiently(self, data: List[int]) -> Dict[str, int]:
        """FIXED: Single pass processing with efficient counting"""
        from collections import Counter
        
        # Single pass - count elements using Counter
        counts = Counter(data)
        
        # Get max and min in one operation
        max_count = max(counts.values()) if counts else 0
        min_count = min(counts.values()) if counts else 0
        
        return {
            'max_count': max_count,
            'min_count': min_count,
            'unique_items': len(counts)
        }
    
    def memory_efficient_processing(self, data: List[int]) -> List[int]:
        """FIXED: Process data in-place without unnecessary copies"""
        # Process data directly without creating copies
        result = []
        for item in data:
            if item % 2 == 0:
                result.append(item * 2)
            else:
                result.append(item)
        
        return result

def benchmark_functions():
    """Benchmark the inefficient functions"""
    processor = DataProcessor()
    
    # Generate test data
    print("Generating test data...")
    data = processor.generate_large_dataset(10000)
    
    # Test efficient sort
    print("\nTesting efficient sort...")
    start_time = time.time()
    sorted_data = processor.efficient_sort(data.copy())
    sort_time = time.time() - start_time
    print(f"Efficient sort time: {sort_time:.4f} seconds")
    
    # Test efficient search
    print("\nTesting efficient search...")
    start_time = time.time()
    found = processor.efficient_search(data, 500)
    search_time = time.time() - start_time
    print(f"Set lookup time: {search_time:.4f} seconds")
    print(f"Found: {found}")
    
    # Test efficient fibonacci
    print("\nTesting efficient fibonacci...")
    start_time = time.time()
    fib_result = processor.efficient_fibonacci(35)
    fib_time = time.time() - start_time
    print(f"Fibonacci(35) time: {fib_time:.4f} seconds")
    print(f"Result: {fib_result}")
    
    # Test efficient data processing
    print("\nTesting efficient data processing...")
    start_time = time.time()
    result = processor.process_data_efficiently(data)
    process_time = time.time() - start_time
    print(f"Data processing time: {process_time:.4f} seconds")
    print(f"Result: {result}")
    
    # Test memory efficient processing
    print("\nTesting memory efficient processing...")
    start_time = time.time()
    processed = processor.memory_efficient_processing(data)
    memory_time = time.time() - start_time
    print(f"Memory efficient processing time: {memory_time:.4f} seconds")
    print(f"Processed {len(processed)} items")

if __name__ == "__main__":
    benchmark_functions()
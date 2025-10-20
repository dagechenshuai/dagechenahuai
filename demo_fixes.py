#!/usr/bin/env python3
"""
Demonstration of the bug fixes
"""

import time
from user_management import UserManager
from performance_issues import DataProcessor

def demo_security_fixes():
    """Demonstrate security fixes"""
    print("=== SECURITY FIXES DEMONSTRATION ===")
    
    # Initialize user manager
    manager = UserManager("demo_users.db")
    
    # Test 1: SQL Injection Protection
    print("\n1. SQL Injection Protection:")
    print("   Before: Direct string concatenation in SQL queries")
    print("   After: Parameterized queries prevent injection")
    
    # Create a test user
    success = manager.create_user("testuser", "password123", "test@example.com")
    print(f"   Created user: {success}")
    
    # Test authentication
    auth_success = manager.authenticate_user("testuser", "password123")
    print(f"   Authentication: {auth_success}")
    
    # Test 2: Secure Password Hashing
    print("\n2. Secure Password Hashing:")
    print("   Before: MD5 (weak, vulnerable to rainbow tables)")
    print("   After: PBKDF2 with salt (secure, resistant to attacks)")
    
    # Show the hash format
    hash_result = manager.hash_password("password123")
    print(f"   Password hash format: {hash_result[:20]}...")
    print(f"   Hash contains salt: {'salt' in hash_result}")
    
    # Test 3: Search functionality with parameterized queries
    print("\n3. Safe Search:")
    users = manager.search_users("test")
    print(f"   Found users: {len(users)}")
    for user in users:
        print(f"   - {user['username']} ({user['email']})")

def demo_performance_fixes():
    """Demonstrate performance fixes"""
    print("\n=== PERFORMANCE FIXES DEMONSTRATION ===")
    
    processor = DataProcessor()
    
    # Generate test data
    print("\n1. Algorithm Efficiency:")
    data = processor.generate_large_dataset(5000)
    print(f"   Generated {len(data)} random numbers")
    
    # Test efficient sorting
    print("\n   Sorting Performance:")
    start_time = time.time()
    sorted_data = processor.efficient_sort(data.copy())
    sort_time = time.time() - start_time
    print(f"   Efficient sort time: {sort_time:.4f} seconds")
    
    # Test efficient searching
    print("\n   Search Performance:")
    start_time = time.time()
    found = processor.efficient_search(data, 500)
    search_time = time.time() - start_time
    print(f"   Set lookup time: {search_time:.4f} seconds")
    print(f"   Found 500: {found}")
    
    # Test efficient fibonacci
    print("\n   Fibonacci Performance:")
    start_time = time.time()
    fib_result = processor.efficient_fibonacci(30)
    fib_time = time.time() - start_time
    print(f"   Fibonacci(30) time: {fib_time:.4f} seconds")
    print(f"   Result: {fib_result}")
    
    # Test efficient data processing
    print("\n2. Data Processing Efficiency:")
    start_time = time.time()
    result = processor.process_data_efficiently(data)
    process_time = time.time() - start_time
    print(f"   Single-pass processing time: {process_time:.4f} seconds")
    print(f"   Unique items: {result['unique_items']}")
    print(f"   Max count: {result['max_count']}")
    print(f"   Min count: {result['min_count']}")
    
    # Test memory efficiency
    print("\n3. Memory Efficiency:")
    start_time = time.time()
    processed = processor.memory_efficient_processing(data)
    memory_time = time.time() - start_time
    print(f"   Memory efficient processing time: {memory_time:.4f} seconds")
    print(f"   Processed items: {len(processed)}")

def main():
    """Run all demonstrations"""
    print("BUG FIXES DEMONSTRATION")
    print("=" * 50)
    
    demo_security_fixes()
    demo_performance_fixes()
    
    print("\n" + "=" * 50)
    print("SUMMARY OF FIXES:")
    print("1. Security: Fixed SQL injection vulnerabilities")
    print("2. Security: Replaced weak MD5 with secure PBKDF2 hashing")
    print("3. Performance: Replaced inefficient algorithms with optimized ones")
    print("4. Performance: Eliminated unnecessary memory copies")
    print("5. Performance: Added memoization for recursive functions")

if __name__ == "__main__":
    main()
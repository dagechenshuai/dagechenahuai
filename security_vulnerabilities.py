#!/usr/bin/env python3
"""
Security Vulnerabilities Demo
"""

import os
import subprocess
import pickle
import json
import hashlib
from typing import Dict, Any

class InsecureFileManager:
    def __init__(self, base_path: str = "/tmp"):
        self.base_path = base_path
    
    def unsafe_file_read(self, filename: str) -> str:
        """BUG: Path traversal vulnerability - no input validation"""
        file_path = os.path.join(self.base_path, filename)
        with open(file_path, 'r') as f:
            return f.read()
    
    def unsafe_file_write(self, filename: str, content: str) -> bool:
        """BUG: Path traversal vulnerability - no input validation"""
        file_path = os.path.join(self.base_path, filename)
        with open(file_path, 'w') as f:
            f.write(content)
        return True
    
    def unsafe_command_execution(self, command: str) -> str:
        """BUG: Command injection vulnerability - using shell=True with user input"""
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout
    
    def unsafe_pickle_load(self, filename: str) -> Any:
        """BUG: Unsafe deserialization - can execute arbitrary code"""
        with open(filename, 'rb') as f:
            return pickle.load(f)
    
    def unsafe_pickle_save(self, filename: str, data: Any) -> bool:
        """BUG: Unsafe serialization - can be exploited for code execution"""
        with open(filename, 'wb') as f:
            pickle.dump(data, f)
        return True

class InsecureWebHandler:
    def __init__(self):
        self.sessions = {}
        self.users = {
            'admin': 'admin123',  # BUG: Hardcoded credentials
            'user1': 'password123'
        }
    
    def weak_password_hash(self, password: str) -> str:
        """BUG: Using weak MD5 hash without salt"""
        return hashlib.md5(password.encode()).hexdigest()
    
    def insecure_authentication(self, username: str, password: str) -> bool:
        """BUG: No rate limiting, weak password hashing"""
        if username in self.users:
            stored_password = self.users[username]
            # BUG: Comparing plain text password with stored hash
            return password == stored_password
        return False
    
    def insecure_session_management(self, username: str) -> str:
        """BUG: Predictable session ID generation"""
        session_id = str(hash(username + str(time.time())))[:8]
        self.sessions[session_id] = username
        return session_id
    
    def check_session(self, session_id: str) -> str:
        """BUG: No session expiration, no secure session validation"""
        return self.sessions.get(session_id, None)

class InsecureDataProcessor:
    def __init__(self):
        self.data = {}
    
    def process_user_input(self, user_data: str) -> Dict[str, Any]:
        """BUG: Unsafe JSON parsing without validation"""
        try:
            # BUG: Direct eval of user input - extremely dangerous
            result = eval(user_data)
            return result
        except:
            # BUG: Fallback to JSON parsing without proper error handling
            return json.loads(user_data)
    
    def store_sensitive_data(self, data: Dict[str, Any]) -> bool:
        """BUG: Storing sensitive data in plain text"""
        self.data.update(data)
        return True
    
    def retrieve_sensitive_data(self, key: str) -> Any:
        """BUG: No access control, no encryption"""
        return self.data.get(key, None)

# Example usage demonstrating vulnerabilities
if __name__ == "__main__":
    print("Security Vulnerabilities Demo")
    print("=" * 40)
    
    # File manager vulnerabilities
    print("\n1. File Manager Vulnerabilities:")
    file_manager = InsecureFileManager()
    
    # This could read any file on the system
    print("Path traversal example (commented out for safety):")
    print("# file_manager.unsafe_file_read('../../../etc/passwd')")
    
    # Command injection example
    print("Command injection example (commented out for safety):")
    print("# file_manager.unsafe_command_execution('ls; cat /etc/passwd')")
    
    # Web handler vulnerabilities
    print("\n2. Web Handler Vulnerabilities:")
    web_handler = InsecureWebHandler()
    
    print("Weak authentication:")
    print(f"Login with hardcoded creds: {web_handler.insecure_authentication('admin', 'admin123')}")
    
    # Data processor vulnerabilities
    print("\n3. Data Processor Vulnerabilities:")
    data_processor = InsecureDataProcessor()
    
    print("Unsafe data processing (commented out for safety):")
    print("# data_processor.process_user_input('__import__(\"os\").system(\"ls\")')")
    
    print("\nStoring sensitive data in plain text:")
    data_processor.store_sensitive_data({
        'credit_card': '1234-5678-9012-3456',
        'ssn': '123-45-6789',
        'password': 'secret123'
    })
    print("Sensitive data stored (insecurely)")
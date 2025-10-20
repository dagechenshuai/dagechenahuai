#!/usr/bin/env python3
"""
User Management System with intentional bugs
"""

import hashlib
import sqlite3
import os
import secrets
from typing import List, Optional

class UserManager:
    def __init__(self, db_path: str = "users.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database with users table"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT UNIQUE,
                password_hash TEXT,
                email TEXT,
                is_admin BOOLEAN DEFAULT FALSE
            )
        ''')
        conn.commit()
        conn.close()
    
    def hash_password(self, password: str) -> str:
        """Hash password using PBKDF2 with salt (FIXED: Using secure hashing algorithm)"""
        # Generate a random salt
        salt = secrets.token_hex(16)
        # Use PBKDF2 with 100,000 iterations
        password_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
        # Return salt + hash for storage
        return f"{salt}:{password_hash.hex()}"
    
    def verify_password(self, password: str, stored_hash: str) -> bool:
        """Verify password against stored hash"""
        try:
            salt, hash_hex = stored_hash.split(':')
            password_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
            return password_hash.hex() == hash_hex
        except ValueError:
            # Handle old MD5 hashes for backward compatibility
            return hashlib.md5(password.encode()).hexdigest() == stored_hash
    
    def create_user(self, username: str, password: str, email: str, is_admin: bool = False) -> bool:
        """Create a new user"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # FIXED: Use parameterized query to prevent SQL injection
            query = "INSERT INTO users (username, password_hash, email, is_admin) VALUES (?, ?, ?, ?)"
            cursor.execute(query, (username, self.hash_password(password), email, is_admin))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error creating user: {e}")
            return False
    
    def authenticate_user(self, username: str, password: str) -> bool:
        """Authenticate user with username and password"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # FIXED: Use parameterized query to prevent SQL injection
        query = "SELECT password_hash FROM users WHERE username = ?"
        cursor.execute(query, (username,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            stored_hash = result[0]
            return self.verify_password(password, stored_hash)
        return False
    
    def get_all_users(self) -> List[dict]:
        """Get all users from database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email, is_admin FROM users")
        users = []
        
        # BUG: Inefficient - loading all users into memory at once
        for row in cursor.fetchall():
            users.append({
                'id': row[0],
                'username': row[1],
                'email': row[2],
                'is_admin': bool(row[3])
            })
        
        conn.close()
        return users
    
    def delete_user(self, user_id: int) -> bool:
        """Delete a user by ID"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting user: {e}")
            return False
    
    def search_users(self, search_term: str) -> List[dict]:
        """Search users by username or email"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # FIXED: Use parameterized query to prevent SQL injection
        query = "SELECT id, username, email, is_admin FROM users WHERE username LIKE ? OR email LIKE ?"
        search_pattern = f"%{search_term}%"
        cursor.execute(query, (search_pattern, search_pattern))
        users = []
        
        for row in cursor.fetchall():
            users.append({
                'id': row[0],
                'username': row[1],
                'email': row[2],
                'is_admin': bool(row[3])
            })
        
        conn.close()
        return users

# Example usage
if __name__ == "__main__":
    manager = UserManager()
    
    # Create some test users
    manager.create_user("admin", "admin123", "admin@example.com", True)
    manager.create_user("user1", "password123", "user1@example.com", False)
    manager.create_user("user2", "mypassword", "user2@example.com", False)
    
    # Test authentication
    print("Authentication test:")
    print(f"admin login: {manager.authenticate_user('admin', 'admin123')}")
    print(f"wrong password: {manager.authenticate_user('admin', 'wrong')}")
    
    # Test search
    print("\nSearch test:")
    users = manager.search_users("admin")
    for user in users:
        print(f"Found user: {user['username']} ({user['email']})")
    
    # Test getting all users
    print("\nAll users:")
    all_users = manager.get_all_users()
    for user in all_users:
        print(f"User: {user['username']} - Admin: {user['is_admin']}")
import re

class ValidationUtils:
    """
    A class containing static methods for input validation.
    Provides comprehensive validation for usernames and passwords.
    """
    
    @staticmethod
    def validate_username(username):
        """
        Validate username requirements.
        
        Args:
            username (str): The username to validate
            
        Returns:
            tuple: (is_valid, error_message)
        """
        if not username:
            return False, "Username cannot be empty."
        
        if len(username) < 5:
            return False, "Username must be at least 5 characters long."
        
        if len(username) > 50:
            return False, "Username cannot exceed 50 characters."
        
        # Check for valid characters (alphanumeric and underscore only)
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            return False, "Username can only contain letters, numbers, and underscores."
        
        # Check if username starts with a letter
        if not re.match(r'^[a-zA-Z]', username):
            return False, "Username must start with a letter."
        
        return True, ""
    
    @staticmethod
    def validate_password(password):
        """
        Validate password strength requirements.
        
        Args:
            password (str): The password to validate
            
        Returns:
            tuple: (is_valid, error_message, suggestions)
        """
        if not password:
            return False, "Password cannot be empty.", []
        
        errors = []
        suggestions = []
        
        # Length check
        if len(password) < 8:
            errors.append("Password must be at least 8 characters long.")
        else:
            suggestions.append("✓ Good length (8+ characters)")
        
        # Uppercase check
        if not re.search(r'[A-Z]', password):
            errors.append("Password must include at least one uppercase letter.")
        else:
            suggestions.append("✓ Contains uppercase letter")
        
        # Lowercase check
        if not re.search(r'[a-z]', password):
            errors.append("Password must include at least one lowercase letter.")
        else:
            suggestions.append("✓ Contains lowercase letter")
        
        # Digit check
        if not re.search(r'\d', password):
            errors.append("Password must include at least one digit.")
        else:
            suggestions.append("✓ Contains digit")
        
        # Special character check
        if not re.search(r'[!@#$%^&*()_+\-=\$\${};\'\\:"|<,./>?]', password):
            errors.append("Password must include at least one special character.")
        else:
            suggestions.append("✓ Contains special character")
        
        if errors:
            error_message = " ".join(errors)
            return False, error_message, suggestions
        
        return True, "", suggestions
    
    @staticmethod
    def validate_password_match(password, confirm_password):
        """
        Check if password and confirm password match.
        
        Args:
            password (str): The original password
            confirm_password (str): The confirmation password
            
        Returns:
            tuple: (is_valid, error_message)
        """
        if password != confirm_password:
            return False, "Passwords do not match."
        return True, ""
    
    @staticmethod
    def hash_password(password):
        """
        Hash a password using SHA-256.
        
        Args:
            password (str): The password to hash
            
        Returns:
            str: The hashed password
        """
        import hashlib
        return hashlib.sha256(password.encode()).hexdigest()
    
    @staticmethod
    def sanitize_input(input_string):
        """
        Sanitize user input to prevent basic injection attacks.
        
        Args:
            input_string (str): The input to sanitize
            
        Returns:
            str: Sanitized input
        """
        # Remove potentially dangerous characters
        sanitized = re.sub(r'[<>"\']', '', input_string)
        return sanitized.strip()
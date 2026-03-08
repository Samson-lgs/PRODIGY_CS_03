"""
Password Complexity Checker
PRODIGY_CS_03 - Prodigy InfoTech Internship Task

This tool assesses password strength based on multiple criteria and provides
detailed feedback to help users create stronger passwords.
"""

import re
import string


class PasswordComplexityChecker:
    """
    A class to evaluate password strength based on various security criteria.
    """
    
    def __init__(self):
        self.min_length = 8
        self.recommended_length = 12
        self.strong_length = 16
        
    def check_length(self, password):
        """Check password length and return score and feedback."""
        length = len(password)
        score = 0
        feedback = []
        
        if length < self.min_length:
            feedback.append(f"❌ Too short! Password should be at least {self.min_length} characters.")
        elif length < self.recommended_length:
            score = 1
            feedback.append(f"⚠️  Length is acceptable ({length} chars), but {self.recommended_length}+ is recommended.")
        elif length < self.strong_length:
            score = 2
            feedback.append(f"✓ Good length ({length} characters).")
        else:
            score = 3
            feedback.append(f"✓✓ Excellent length ({length} characters)!")
            
        return score, feedback
    
    def check_uppercase(self, password):
        """Check for uppercase letters."""
        if re.search(r'[A-Z]', password):
            count = len(re.findall(r'[A-Z]', password))
            return 1, [f"✓ Contains uppercase letters ({count} found)."]
        return 0, ["❌ Missing uppercase letters (A-Z)."]
    
    def check_lowercase(self, password):
        """Check for lowercase letters."""
        if re.search(r'[a-z]', password):
            count = len(re.findall(r'[a-z]', password))
            return 1, [f"✓ Contains lowercase letters ({count} found)."]
        return 0, ["❌ Missing lowercase letters (a-z)."]
    
    def check_numbers(self, password):
        """Check for numeric digits."""
        if re.search(r'\d', password):
            count = len(re.findall(r'\d', password))
            return 1, [f"✓ Contains numbers ({count} found)."]
        return 0, ["❌ Missing numeric digits (0-9)."]
    
    def check_special_characters(self, password):
        """Check for special characters."""
        special_chars = string.punctuation
        if re.search(f'[{re.escape(special_chars)}]', password):
            count = len(re.findall(f'[{re.escape(special_chars)}]', password))
            return 2, [f"✓✓ Contains special characters ({count} found)."]
        return 0, ["❌ Missing special characters (!@#$%^&* etc.)."]
    
    def check_common_patterns(self, password):
        """Check for common weak patterns."""
        feedback = []
        penalty = 0
        
        # Check for sequential characters
        if re.search(r'(012|123|234|345|456|567|678|789|890|abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)', password.lower()):
            feedback.append("⚠️  Contains sequential characters (e.g., 123, abc).")
            penalty += 1
        
        # Check for repeated characters
        if re.search(r'(.)\1{2,}', password):
            feedback.append("⚠️  Contains repeated characters (e.g., aaa, 111).")
            penalty += 1
        
        # Check for common words
        common_words = ['password', 'admin', 'user', 'login', 'welcome', 'qwerty', 'letmein']
        for word in common_words:
            if word in password.lower():
                feedback.append(f"⚠️  Contains common word: '{word}'.")
                penalty += 1
                break
        
        if not feedback:
            feedback.append("✓ No common weak patterns detected.")
        
        return -penalty, feedback
    
    def check_character_diversity(self, password):
        """Check for character diversity."""
        unique_chars = len(set(password))
        total_chars = len(password)
        
        if total_chars == 0:
            return 0, []
        
        diversity_ratio = unique_chars / total_chars
        
        if diversity_ratio >= 0.8:
            return 1, [f"✓ High character diversity ({unique_chars}/{total_chars} unique)."]
        elif diversity_ratio >= 0.6:
            return 0, [f"⚠️  Moderate character diversity ({unique_chars}/{total_chars} unique)."]
        else:
            return -1, [f"⚠️  Low character diversity ({unique_chars}/{total_chars} unique)."]
    
    def evaluate_password(self, password):
        """
        Evaluate the password and return detailed results.
        
        Returns:
            dict: Contains score, strength level, and detailed feedback
        """
        if not password:
            return {
                'score': 0,
                'max_score': 10,
                'strength': 'Invalid',
                'feedback': ['❌ Password cannot be empty!'],
                'suggestions': ['Please enter a password.']
            }
        
        total_score = 0
        all_feedback = []
        
        # Run all checks
        score, feedback = self.check_length(password)
        total_score += score
        all_feedback.extend(feedback)
        
        score, feedback = self.check_uppercase(password)
        total_score += score
        all_feedback.extend(feedback)
        
        score, feedback = self.check_lowercase(password)
        total_score += score
        all_feedback.extend(feedback)
        
        score, feedback = self.check_numbers(password)
        total_score += score
        all_feedback.extend(feedback)
        
        score, feedback = self.check_special_characters(password)
        total_score += score
        all_feedback.extend(feedback)
        
        score, feedback = self.check_common_patterns(password)
        total_score += score
        all_feedback.extend(feedback)
        
        score, feedback = self.check_character_diversity(password)
        total_score += score
        all_feedback.extend(feedback)
        
        # Determine strength level
        max_score = 10
        strength, suggestions = self.get_strength_level(total_score, password)
        
        return {
            'score': max(0, total_score),
            'max_score': max_score,
            'strength': strength,
            'feedback': all_feedback,
            'suggestions': suggestions
        }
    
    def get_strength_level(self, score, password):
        """Determine the strength level and provide suggestions."""
        suggestions = []
        
        if score < 3:
            strength = 'Very Weak'
            suggestions.append("🔴 Your password is very weak and easily guessable.")
            suggestions.append("→ Use at least 12 characters with mixed case, numbers, and symbols.")
            
        elif score < 5:
            strength = 'Weak'
            suggestions.append("🟠 Your password is weak and could be improved.")
            suggestions.append("→ Add more character types and increase length.")
            
        elif score < 7:
            strength = 'Moderate'
            suggestions.append("🟡 Your password is moderate but could be stronger.")
            suggestions.append("→ Consider adding more special characters and length.")
            
        elif score < 9:
            strength = 'Strong'
            suggestions.append("🟢 Your password is strong!")
            suggestions.append("→ Minor improvements could make it even better.")
            
        else:
            strength = 'Very Strong'
            suggestions.append("🟢🟢 Excellent! Your password is very strong!")
            suggestions.append("→ This password meets all security requirements.")
        
        return strength, suggestions


def print_separator(char='=', length=60):
    """Print a separator line."""
    print(char * length)


def display_results(results):
    """Display the password evaluation results in a formatted way."""
    print_separator()
    print("PASSWORD STRENGTH ANALYSIS")
    print_separator()
    
    # Display score
    score = results['score']
    max_score = results['max_score']
    strength = results['strength']
    
    print(f"\nStrength Level: {strength}")
    print(f"Score: {score}/{max_score}")
    
    # Visual strength bar
    bar_length = 30
    filled_length = int(bar_length * score / max_score)
    bar = '█' * filled_length + '░' * (bar_length - filled_length)
    print(f"[{bar}] {int(score/max_score*100)}%")
    
    # Display detailed feedback
    print("\nDetailed Analysis:")
    print_separator('-')
    for item in results['feedback']:
        print(f"  {item}")
    
    # Display suggestions
    print("\nRecommendations:")
    print_separator('-')
    for suggestion in results['suggestions']:
        print(f"  {suggestion}")
    
    print_separator()


def main():
    """Main function to run the password complexity checker."""
    print("\n" + "=" * 60)
    print(" " * 15 + "PASSWORD COMPLEXITY CHECKER")
    print(" " * 12 + "PRODIGY_CS_03 - Prodigy InfoTech")
    print("=" * 60)
    
    checker = PasswordComplexityChecker()
    
    while True:
        print("\nOptions:")
        print("1. Check a password")
        print("2. View password tips")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            password = input("\nEnter password to check: ")
            results = checker.evaluate_password(password)
            display_results(results)
            
        elif choice == '2':
            print_separator()
            print("PASSWORD SECURITY TIPS")
            print_separator()
            print("""
  ✓ Use at least 12-16 characters (longer is better)
  ✓ Mix uppercase and lowercase letters
  ✓ Include numbers (0-9)
  ✓ Add special characters (!@#$%^&*()_+-=[]{}|;:,.<>?)
  ✓ Avoid common words, names, and dates
  ✓ Don't use sequential characters (123, abc)
  ✓ Avoid repeated characters (aaa, 111)
  ✓ Use unique passwords for different accounts
  ✓ Consider using a passphrase (e.g., "Coffee!Morning@2024#Happy")
  ✓ Use a password manager for complex passwords
            """)
            print_separator()
            
        elif choice == '3':
            print("\nThank you for using Password Complexity Checker!")
            print("Stay secure! 🔒\n")
            break
            
        else:
            print("\n❌ Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()

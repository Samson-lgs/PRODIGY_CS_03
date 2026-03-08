"""
Smart Password Manager & Generator
PRODIGY_CS_03 - Prodigy InfoTech Internship Task

Advanced password manager that generates strong passwords and provides
smart suggestions to improve weak passwords automatically.
"""

import re
import string
import random
import secrets
import os
from datetime import datetime

# Try to import colorama for colored output
try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
    COLORS_AVAILABLE = True
except ImportError:
    COLORS_AVAILABLE = False
    class Fore:
        RED = YELLOW = GREEN = CYAN = MAGENTA = BLUE = WHITE = LIGHTBLUE_EX = LIGHTGREEN_EX = LIGHTYELLOW_EX = LIGHTRED_EX = RESET = ''
    class Back:
        RED = YELLOW = GREEN = CYAN = MAGENTA = BLUE = BLACK = RESET = ''
    class Style:
        BRIGHT = DIM = NORMAL = RESET_ALL = ''


class PasswordGenerator:
    """Generate secure random passwords with customizable options."""
    
    def __init__(self):
        self.uppercase = string.ascii_uppercase
        self.lowercase = string.ascii_lowercase
        self.digits = string.digits
        self.special = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    def generate_password(self, length=16, use_upper=True, use_lower=True, 
                         use_digits=True, use_special=True, memorable=False):
        """Generate a secure random password."""
        if memorable:
            return self.generate_memorable_password()
        
        # Build character pool
        chars = ""
        required = []
        
        if use_upper:
            chars += self.uppercase
            required.append(secrets.choice(self.uppercase))
        if use_lower:
            chars += self.lowercase
            required.append(secrets.choice(self.lowercase))
        if use_digits:
            chars += self.digits
            required.append(secrets.choice(self.digits))
        if use_special:
            chars += self.special
            required.append(secrets.choice(self.special))
        
        if not chars:
            return None
        
        # Generate remaining characters
        remaining_length = length - len(required)
        if remaining_length > 0:
            password_chars = required + [secrets.choice(chars) for _ in range(remaining_length)]
        else:
            password_chars = required
        
        # Shuffle to avoid predictable patterns
        random.shuffle(password_chars)
        
        return ''.join(password_chars)
    
    def generate_memorable_password(self):
        """Generate a memorable passphrase-style password."""
        words = [
            'Coffee', 'Ocean', 'Mountain', 'Tiger', 'Eagle', 'Dragon', 'Phoenix',
            'Thunder', 'Lightning', 'River', 'Forest', 'Crystal', 'Diamond',
            'Silver', 'Golden', 'Sunset', 'Sunrise', 'Midnight', 'Dawn',
            'Storm', 'Winter', 'Summer', 'Spring', 'Autumn', 'Warrior',
            'Knight', 'Wizard', 'Hunter', 'Ranger', 'Shadow', 'Light'
        ]
        
        # Select 2-3 random words
        selected_words = [secrets.choice(words) for _ in range(random.randint(2, 3))]
        
        # Add random number
        number = secrets.randbelow(9999)
        
        # Add random special character
        special = secrets.choice(self.special)
        
        # Combine with variations
        password = ''.join(selected_words) + special + str(number)
        
        return password
    
    def generate_multiple(self, count=5, length=16):
        """Generate multiple password suggestions."""
        passwords = []
        
        # Mix of different styles
        passwords.append(self.generate_password(length, True, True, True, True))
        passwords.append(self.generate_password(length + 2, True, True, True, True))
        passwords.append(self.generate_memorable_password())
        
        # Add more random ones
        for _ in range(count - 3):
            passwords.append(self.generate_password(
                random.randint(14, 20),
                True, True, True, True
            ))
        
        return passwords


class PasswordImprover:
    """Analyze weak passwords and suggest improvements."""
    
    def __init__(self):
        self.generator = PasswordGenerator()
    
    def analyze_weakness(self, password):
        """Identify specific weaknesses in a password."""
        weaknesses = []
        
        if len(password) < 8:
            weaknesses.append(("length", "Too short"))
        elif len(password) < 12:
            weaknesses.append(("length", "Could be longer"))
        
        if not re.search(r'[A-Z]', password):
            weaknesses.append(("uppercase", "No uppercase letters"))
        elif len(re.findall(r'[A-Z]', password)) < 2:
            weaknesses.append(("uppercase", "Only 1 uppercase letter"))
        
        if not re.search(r'[a-z]', password):
            weaknesses.append(("lowercase", "No lowercase letters"))
        elif len(re.findall(r'[a-z]', password)) < 2:
            weaknesses.append(("lowercase", "Only 1 lowercase letter"))
        
        if not re.search(r'\d', password):
            weaknesses.append(("digits", "No numbers"))
        elif len(re.findall(r'\d', password)) < 2:
            weaknesses.append(("digits", "Only 1 number"))
        
        special_chars = string.punctuation
        if not re.search(f'[{re.escape(special_chars)}]', password):
            weaknesses.append(("special", "No special characters"))
        
        # Check patterns
        if re.search(r'(012|123|234|345|456|567|678|789|abc|bcd|cde)', password.lower()):
            weaknesses.append(("pattern", "Sequential characters"))
        
        if re.search(r'(.)\1{2,}', password):
            weaknesses.append(("pattern", "Repeated characters"))
        
        return weaknesses
    
    def improve_password(self, password):
        """Generate improved versions of a weak password."""
        improvements = []
        weaknesses = self.analyze_weakness(password)
        
        # Strategy 1: Fix specific weaknesses
        improved = password
        
        for weakness_type, _ in weaknesses:
            if weakness_type == "length":
                improved += secrets.choice(string.digits + string.punctuation)
            elif weakness_type == "uppercase":
                improved += secrets.choice(string.ascii_uppercase)
            elif weakness_type == "lowercase":
                improved += secrets.choice(string.ascii_lowercase)
            elif weakness_type == "digits":
                improved += str(secrets.randbelow(99))
            elif weakness_type == "special":
                improved += secrets.choice("!@#$%^&*")
        
        if improved != password:
            improvements.append(("Enhanced Original", improved))
        
        # Strategy 2: Add complexity to original
        prefix = secrets.choice(string.ascii_uppercase)
        suffix = secrets.choice("!@#$%") + str(secrets.randbelow(999))
        improvements.append(("Wrapped Original", f"{prefix}{password}{suffix}"))
        
        # Strategy 3: Transform original
        transformed = self.transform_password(password)
        if transformed != password:
            improvements.append(("Transformed", transformed))
        
        # Strategy 4: Generate related strong password
        base = ''.join(c for c in password if c.isalnum())[:8]
        strong = base.capitalize() + secrets.choice("!@#$") + str(secrets.randbelow(9999)) + secrets.choice("&*")
        improvements.append(("Smart Generated", strong))
        
        # Strategy 5: Completely new strong password
        improvements.append(("Recommended New", self.generator.generate_password(16)))
        
        return improvements
    
    def transform_password(self, password):
        """Transform weak password using character substitutions."""
        # Common leet speak substitutions
        substitutions = {
            'a': '@', 'e': '3', 'i': '!', 'o': '0', 's': '$', 't': '7', 'l': '1'
        }
        
        transformed = list(password)
        
        # Apply some random substitutions
        for i, char in enumerate(transformed):
            if char.lower() in substitutions and random.random() > 0.5:
                transformed[i] = substitutions[char.lower()] if char.islower() else substitutions[char.lower()].upper()
        
        result = ''.join(transformed)
        
        # Add complexity if needed
        if len(result) < 12:
            result += secrets.choice("!@#$") + str(secrets.randbelow(99))
        
        return result


class PasswordStrengthChecker:
    """Quick password strength evaluation."""
    
    def calculate_strength(self, password):
        """Calculate password strength score."""
        if not password:
            return 0, "Invalid"
        
        score = 0
        
        # Length scoring
        if len(password) >= 16:
            score += 3
        elif len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        
        # Character variety
        if re.search(r'[A-Z]', password):
            score += 1
        if re.search(r'[a-z]', password):
            score += 1
        if re.search(r'\d', password):
            score += 1
        if re.search(f'[{re.escape(string.punctuation)}]', password):
            score += 2
        
        # Calculate percentage
        max_score = 9
        percentage = (score / max_score) * 100
        
        if percentage < 40:
            return percentage, "Weak"
        elif percentage < 60:
            return percentage, "Fair"
        elif percentage < 80:
            return percentage, "Good"
        else:
            return percentage, "Strong"


def clear_screen():
    """Clear console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Print application header."""
    header = f"""
{Fore.CYAN}{Style.BRIGHT}╔═══════════════════════════════════════════════════════════════════════╗
║                                                                       ║
║           {Fore.YELLOW}🔐  SMART PASSWORD MANAGER & GENERATOR  🔐{Fore.CYAN}              ║
║                                                                       ║
║              {Fore.GREEN}PRODIGY_CS_03 - Prodigy InfoTech{Fore.CYAN}                         ║
║                                                                       ║
╚═══════════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(header)


def print_menu():
    """Display main menu."""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}┌─────────────────────────────────────────────┐{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{Style.BRIGHT}│              MAIN MENU                      │{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{Style.BRIGHT}└─────────────────────────────────────────────┘{Style.RESET_ALL}\n")
    
    print(f"  {Fore.GREEN}1.{Style.RESET_ALL} {Fore.WHITE}🎲 Generate Strong Password{Style.RESET_ALL}")
    print(f"  {Fore.GREEN}2.{Style.RESET_ALL} {Fore.WHITE}💡 Improve Weak Password{Style.RESET_ALL}")
    print(f"  {Fore.GREEN}3.{Style.RESET_ALL} {Fore.WHITE}🔍 Check Password Strength{Style.RESET_ALL}")
    print(f"  {Fore.GREEN}4.{Style.RESET_ALL} {Fore.WHITE}📋 Generate Multiple Passwords{Style.RESET_ALL}")
    print(f"  {Fore.GREEN}5.{Style.RESET_ALL} {Fore.WHITE}🚪 Exit{Style.RESET_ALL}\n")


def display_generated_passwords(passwords, title="Generated Passwords"):
    """Display generated password options."""
    print(f"\n{Fore.YELLOW}{Style.BRIGHT}{'═' * 75}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{Style.BRIGHT}{title}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{Style.BRIGHT}{'═' * 75}{Style.RESET_ALL}\n")
    
    checker = PasswordStrengthChecker()
    
    for i, pwd in enumerate(passwords, 1):
        percentage, strength = checker.calculate_strength(pwd)
        
        # Color based on strength
        if strength == "Weak":
            color = Fore.LIGHTRED_EX
            icon = "🔴"
        elif strength == "Fair":
            color = Fore.LIGHTYELLOW_EX
            icon = "🟡"
        elif strength == "Good":
            color = Fore.LIGHTBLUE_EX
            icon = "🔵"
        else:
            color = Fore.LIGHTGREEN_EX
            icon = "🟢"
        
        print(f"  {Fore.CYAN}{i}.{Style.RESET_ALL} {Fore.WHITE}{pwd}{Style.RESET_ALL}")
        print(f"     {color}└─ {strength} {icon} ({percentage:.0f}% strength, {len(pwd)} chars){Style.RESET_ALL}\n")
    
    print(f"{Fore.YELLOW}{Style.BRIGHT}{'═' * 75}{Style.RESET_ALL}\n")


def display_improvements(original, improvements):
    """Display password improvement suggestions."""
    print(f"\n{Fore.YELLOW}{Style.BRIGHT}{'═' * 75}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{Style.BRIGHT}PASSWORD IMPROVEMENT SUGGESTIONS{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{Style.BRIGHT}{'═' * 75}{Style.RESET_ALL}\n")
    
    # Show original
    checker = PasswordStrengthChecker()
    percentage, strength = checker.calculate_strength(original)
    
    color = Fore.LIGHTRED_EX if strength == "Weak" else Fore.LIGHTYELLOW_EX
    
    print(f"{Fore.WHITE}Original Password:{Style.RESET_ALL} {color}{original}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Current Strength:{Style.RESET_ALL} {color}{strength} ({percentage:.0f}%){Style.RESET_ALL}\n")
    
    print(f"{Fore.CYAN}{Style.BRIGHT}{'─' * 75}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{Style.BRIGHT}Suggested Improvements:{Style.RESET_ALL}\n")
    
    for i, (strategy, improved) in enumerate(improvements, 1):
        percentage, strength = checker.calculate_strength(improved)
        
        if strength == "Strong":
            color = Fore.LIGHTGREEN_EX
            icon = "🟢"
        elif strength == "Good":
            color = Fore.LIGHTBLUE_EX
            icon = "🔵"
        else:
            color = Fore.LIGHTYELLOW_EX
            icon = "🟡"
        
        print(f"  {Fore.CYAN}{i}. {Fore.YELLOW}{strategy}{Style.RESET_ALL}")
        print(f"     {Fore.WHITE}{improved}{Style.RESET_ALL}")
        print(f"     {color}└─ {strength} {icon} ({percentage:.0f}% strength, {len(improved)} chars){Style.RESET_ALL}\n")
    
    print(f"{Fore.YELLOW}{Style.BRIGHT}{'═' * 75}{Style.RESET_ALL}\n")


def generate_password_menu():
    """Interactive password generation menu."""
    generator = PasswordGenerator()
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}PASSWORD GENERATION OPTIONS{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'─' * 75}{Style.RESET_ALL}\n")
    
    # Get user preferences
    try:
        length = input(f"{Fore.YELLOW}Password length (default 16):{Style.RESET_ALL} ").strip()
        length = int(length) if length else 16
        length = max(8, min(length, 128))  # Limit between 8-128
    except:
        length = 16
    
    print(f"\n{Fore.WHITE}Include:{Style.RESET_ALL}")
    use_upper = input(f"  Uppercase letters (Y/n): ").strip().lower() != 'n'
    use_lower = input(f"  Lowercase letters (Y/n): ").strip().lower() != 'n'
    use_digits = input(f"  Numbers (Y/n): ").strip().lower() != 'n'
    use_special = input(f"  Special characters (Y/n): ").strip().lower() != 'n'
    memorable = input(f"  Use memorable format (y/N): ").strip().lower() == 'y'
    
    # Generate passwords
    passwords = []
    if memorable:
        passwords = [generator.generate_memorable_password() for _ in range(5)]
    else:
        passwords = [
            generator.generate_password(length, use_upper, use_lower, use_digits, use_special)
            for _ in range(5)
        ]
    
    display_generated_passwords(passwords, f"Generated {length}-Character Passwords")


def main():
    """Main program loop."""
    generator = PasswordGenerator()
    improver = PasswordImprover()
    checker = PasswordStrengthChecker()
    
    if not COLORS_AVAILABLE:
        print(f"\n💡 TIP: Install 'colorama' for colored output!")
        print(f"   Run: pip install colorama\n")
        input("Press Enter to continue...")
    
    while True:
        clear_screen()
        print_header()
        print_menu()
        
        choice = input(f"{Fore.CYAN}Enter your choice (1-5):{Style.RESET_ALL} ").strip()
        
        if choice == "1":
            # Generate strong password
            generate_password_menu()
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == "2":
            # Improve weak password
            print(f"\n{Fore.CYAN}{'─' * 75}{Style.RESET_ALL}")
            password = input(f"{Fore.YELLOW}Enter your weak/moderate password:{Style.RESET_ALL} ").strip()
            
            if password:
                improvements = improver.improve_password(password)
                display_improvements(password, improvements)
            else:
                print(f"\n{Fore.RED}❌ Password cannot be empty!{Style.RESET_ALL}\n")
            
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == "3":
            # Check password strength
            print(f"\n{Fore.CYAN}{'─' * 75}{Style.RESET_ALL}")
            password = input(f"{Fore.YELLOW}Enter password to check:{Style.RESET_ALL} ").strip()
            
            if password:
                percentage, strength = checker.calculate_strength(password)
                
                if strength == "Weak":
                    color = Fore.LIGHTRED_EX
                elif strength == "Fair":
                    color = Fore.LIGHTYELLOW_EX
                elif strength == "Good":
                    color = Fore.LIGHTBLUE_EX
                else:
                    color = Fore.LIGHTGREEN_EX
                
                print(f"\n{Fore.WHITE}Password Strength:{Style.RESET_ALL} {color}{strength} ({percentage:.0f}%){Style.RESET_ALL}")
                
                if strength in ["Weak", "Fair"]:
                    suggest = input(f"\n{Fore.YELLOW}Would you like suggestions to improve it? (Y/n):{Style.RESET_ALL} ").strip().lower()
                    if suggest != 'n':
                        improvements = improver.improve_password(password)
                        display_improvements(password, improvements)
            else:
                print(f"\n{Fore.RED}❌ Password cannot be empty!{Style.RESET_ALL}\n")
            
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == "4":
            # Generate multiple passwords
            try:
                count = input(f"\n{Fore.YELLOW}How many passwords to generate (default 5):{Style.RESET_ALL} ").strip()
                count = int(count) if count else 5
                count = max(1, min(count, 20))  # Limit 1-20
            except:
                count = 5
            
            passwords = generator.generate_multiple(count, 16)
            display_generated_passwords(passwords, f"Top {count} Password Suggestions")
            
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == "5":
            # Exit
            clear_screen()
            print(f"\n{Fore.CYAN}{Style.BRIGHT}{'═' * 75}")
            print(f"                           👋 THANK YOU! 👋")
            print(f"{'═' * 75}{Style.RESET_ALL}\n")
            print(f"{Fore.GREEN}Thank you for using Smart Password Manager!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Keep your passwords strong and secure! 🔒{Style.RESET_ALL}")
            print(f"\n{Fore.CYAN}Project: {Fore.WHITE}PRODIGY_CS_03{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Organization: {Fore.WHITE}Prodigy InfoTech{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Date: {Fore.WHITE}{datetime.now().strftime('%B %d, %Y')}{Style.RESET_ALL}\n")
            break
        else:
            print(f"\n{Fore.RED}❌ Invalid choice. Please enter 1-5.{Style.RESET_ALL}")
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")


if __name__ == "__main__":
    main()

# PRODIGY_CS_03 - Password Security Suite

## 🎨 Three Tools Available!
- **Password Checker**: `password_checker.py` - Analyzes password strength with detailed feedback
- **Password Manager**: `password_manager.py` - 🆕 Smart generator & automatic improvement suggestions
- **Enhanced UI/UX Version**: `password_checker_enhanced.py` - Professional colorful interface (optional)

## 📋 Task Description
**Prodigy InfoTech Cybersecurity Internship - Task 03**

Build a tool that assesses the strength of a password based on criteria such as length, presence of uppercase and lowercase letters, numbers, and special characters. Provide feedback to users on the password's strength.

## 🔐 Features

### Password Analysis Criteria
The tool evaluates passwords based on the following criteria:

1. **Length Check**
   - Minimum: 8 characters
   - Recommended: 12+ characters
   - Strong: 16+ characters

2. **Character Type Checks**
   - Uppercase letters (A-Z)
   - Lowercase letters (a-z)
   - Numbers (0-9)
   - Special characters (!@#$%^&* etc.)

3. **Advanced Security Checks**
   - Common weak patterns detection
   - Sequential character detection (123, abc)
   - Repeated character detection (aaa, 111)
   - Common word detection (password, admin, etc.)
   - Character diversity analysis

### Strength Levels
- 🔴 **Very Weak**: Score < 3/10
- 🟠 **Weak**: Score 3-4/10
- 🟡 **Moderate**: Score 5-6/10
- 🟢 **Strong**: Score 7-8/10
- 🟢🟢 **Very Strong**: Score 9-10/10

## 🚀 How to Use

### 1. Password Checker (Standard Version)
```bash
python password_checker.py
```
Analyzes password strength with detailed scoring and recommendations.

### 2. Smart Password Manager 🆕 (RECOMMENDED!)
```bash
python password_manager.py
```

**Key Features:**
- 🎲 **Auto-Generate Strong Passwords** - Create secure random passwords
- 💡 **Smart Improvement Suggestions** - Automatically suggests better versions of weak passwords
- 🔍 **Quick Strength Check** - Instant password analysis
- 📋 **Bulk Generation** - Generate multiple password options at once

**What Makes It Smart:**
- Detects weak passwords and provides 5 improved versions automatically
- Uses cryptographically secure random generation
- Offers both random and memorable password styles
- Customizable length and character requirements
- Real-time strength visualization

**Menu Options:**
1. **Generate Strong Password** - Create new secure passwords with custom options
2. **Improve Weak Password** - Enter your weak password, get 5 smart improvements
3. **Check Password Strength** - Quick analysis with auto-suggestions
4. **Generate Multiple Passwords** - Get 5-20 password options instantly
5. **Exit**

### 3. Enhanced UI/UX Version (Optional - For Demos)
```bash
python password_checker_enhanced.py
```

**For the best visual experience with the Enhanced version:**
```bash
pip install colorama
python password_checker_enhanced.py
```

### Enhanced Version Features
✨ **Professional UI/UX Design**
- Colorful terminal interface with styled boxes and borders
- Visual progress bars showing password strength
- Color-coded indicators (red, yellow, blue, green)
- Emoji icons for better visual communication
- Animated loading effects

📊 **Enhanced Menu Options**
1. **Check Password Strength** - Comprehensive analysis with visual feedback
2. **Password Security Tips** - Categorized security guidelines
3. **Password Statistics** - Real-world facts and cracking time estimates
4. **Exit** - Professional exit message

🎯 **Better Visual Feedback**
- Character-by-character analysis with visual bars
- Color-coded security warnings
- Organized recommendations section
- Professional header and footer designs

### Menu Options (Standard Version)
1. **Check a password** - Analyze password strength
2. **View password tips** - Display security best practices
3. **Exit** - Close the program

### Example Usage
```
Enter password to check: MyP@ssw0rd2024!

PASSWORD STRENGTH ANALYSIS
============================================================

Strength Level: Strong
Score: 8/10
[████████████████████████░░░░░░] 80%

Detailed Analysis:
----------------------------------------------------------
  ✓ Good length (14 characters).
  ✓ Contains uppercase letters (2 found).
  ✓ Contains lowercase letters (7 found).
  ✓ Contains numbers (4 found).
  ✓✓ Contains special characters (2 found).
  ✓ No common weak patterns detected.
  ✓ High character diversity (12/14 unique).

Recommendations:
----------------------------------------------------------
  🟢 Your password is strong!
  → Minor improvements could make it even better.
============================================================
```

## 📊 Scoring System

The password checker uses a 10-point scoring system:

| Criteria | Points |
|----------|--------|
| Length (8-11 chars) | 1 |
| Length (12-15 chars) | 2 |
| Length (16+ chars) | 3 |
| Uppercase letters | 1 |
| Lowercase letters | 1 |
| Numbers | 1 |
| Special characters | 2 |
| Character diversity | -1 to 1 |
| Pattern detection | -1 to -3 |

## 🛡️ Password Security Tips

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

## 📁 Project Structure
```
PRODIGY_CS_03/
│
├── password_checker.py    # Main password checker program
└── README.md             # Project documentation
```

## 💻 Requirements
- Python 3.6 or higher
- No external libraries required (uses built-in modules)

## 🎯 Learning Outcomes
- Understanding password security principles
- Implementing character pattern recognition
- Using regular expressions for string analysis
- Creating user-friendly command-line interfaces
- Applying security best practices

## 👨‍💻 Author
Developed as part of the Prodigy InfoTech Cybersecurity Internship Program

## 📝 License
This project is created for educational purposes as part of an internship task.

---
**Stay Secure! 🔒**
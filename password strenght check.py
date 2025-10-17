password = input("Enter your password: ")

def check_password_strength(password):

    score = 0    
    feedback = []

    has_lowercase = False
    has_uppercase = False
    has_digit = False   
    has_special = False

    for char in password: 
        if 'a' <= char <= 'z':
            has_lowercase = True  

        elif 'A' <= char <= 'Z':
            has_uppercase = True

        elif '0' <= char <= '9':
            has_digit = True  
        
        else:
            has_special = True  

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if has_lowercase:
        score += 1
    else: 
        feedback.append("Password should include at least one lowercase letter.")   

    if has_uppercase:
        score += 1
    else:
        feedback.append("Password should include at least one uppercase letter.")

    if has_digit:
        score += 1  
    else:
        feedback.append("Password should include at least one digit.")

    if has_special:
            score += 1  
    else:
        feedback.append("Password should include at least one special character.")

    return score, feedback


def main():

    print("welcome to the password strength checker!")
    while True:
        password = input("Enter your password (or type 'exit' to quit): ")

        if password.lower() == 'quit':
            break

        if not password:
            print("Password cannot be empty. Please try again.")
            continue

        score, feedback = check_password_strength(password)

        if score == 5:
            rating = "excellent"
        elif score == 4:
            rating = "strong"
        elif score == 2:
            rating = "midium"
        else:
            rating = "weak"
        print("-" * 30)
        print(f"Password strength: {rating} ({score}/5)")

        if feedback:
            print("improvements needed:")
            for item in feedback:
                print(f"- {item}")
        print("-" * 30)
if __name__ == "__main__":
    main()                    

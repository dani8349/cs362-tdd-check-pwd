def check_pwd(pwd):
    if len(pwd) < 8 or len(pwd) > 20:
        return False
    if not any(c.islower() for c in pwd):
        return False
    if not any(c.isupper() for c in pwd):
        return False
    if not any(c.isdigit() for c in pwd):
        return False
        
    allowed_symbols = "~`!@#$%^&*()_+-="
    if not any(c in allowed_symbols for c in pwd):
        return False
        
    return True

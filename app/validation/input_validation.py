def is_number(value):
   return value.isdigit()
def not_empty(value):
    return value.strip() !=""
 
def only_char(value):
   return value.isalpha()

def validate_username(username):
   return username.isalpha()
def validate_password(password):
   return password.isdigit() and len(password)<=8
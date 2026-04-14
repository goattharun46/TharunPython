def check_credentials(username,password):
  if username=='admin' and password=='1234':
      return True
  else:
      return False

def login():
    username=input('Enter username:')
    password=input('Enter password:')
    if check_credentials(username,password):
        print('login successfully')
    else:
        print('Invalid login')
login()
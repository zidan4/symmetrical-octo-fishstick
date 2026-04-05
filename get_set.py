
from datetime import datetime
#self._email.  making it private     protected
#self.__password. impossible to access the variable    private 
class User:
  def __init__(self, name, email, password):
    self.name = name
    self._email = email
    self.__password = password



  def get_email(self):
    print(f"Email accessed at {datetime.now()}")
    return self._email

  @property   #Python way for a gettter
  def email(self):
    print(f"Email accesed at {datetime.now()}")
    return self._email
  
  def set_email(self, new_email):
    if "@" in new_email:
      self._email = new_email
    else:
      raise TypeError("Invalid Error")
    
  @email.setter  #python way of a setter
  def email(self, new_email):
    if "@" in new_email:
      self._email = new_email



  def get_password(self):
    return self.__password
  
user4 = User("Jane", "jane@example.com", "pass123")
print(user4.get_password())
user4.set_email("janedoe@company.com")
print(user4.get_email())
print(user4.email) #python way for a getter

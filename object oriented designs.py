class DailyMessage:
 def  __init__(self):
  self.message=""
 def get_message(self):
   self.message=input("enter a message please : ")
 def print_message(self):
  print("message has been turned into uppercase:",self.message.upper())
daily_text=DailyMessage()
daily_text.get_message()
daily_text.print_message()
class helper_session:
 def __init__(self):
  print("daily helper sesson created")
 def __del__(self):
  print("daily helper session has ended")
def create_session():
 print("helper session being built")
 session=helper_session()
 print("session is built")
 return session
print("")
print("calling the creat_session() funtion")
session_obj=create_session()
print("prograhm still running")

class pair_finder:
 def find_pair(self,numbers,target):
  lookup={}
  for index, number in enumerate(numbers):
   needed_number = target -number
   if needed_number in lookup:
     return (lookup[needed_number],index)
   lookup[number]=index
  return None
numbers=(10,20,30,40,50,60,70)
target_value=int(input("enter target sum to search: "))
result=pair_finder().find_pair(numbers,target_value)
if result is not None:
 print("index1=%d,index2=%d" % result)
else:
 print("no matching pair found.")

del session_obj
print("prograhm end")
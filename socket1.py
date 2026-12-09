
# import socket
# s = socket.socket()
# print(s)
# s.close() 
# ****************************************************************************************

# with open("test.txt", "w") as f:
#   f.write("hello badhon\n")
#   f.write("hello bappy\n")

# with open("test.txt","r") as f:
#   print(f.read())

# ********************************************************************************

with open("test.txt", "a") as badhon:
  badhon.write("Biniraj badhon baidya \n")
  badhon.write("biniraj bappy baidya\n")

with open("test.txt","r") as badhon:
  print(badhon.read())
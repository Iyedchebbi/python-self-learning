def converter(message):
   message_converted = message.split(" ")  # ["im" , "sad" , ":("]
   output =" "
   for ch in message_converted :
      output += emoji.get(ch,ch) + " "     	
   return output


emoji = {
  ':)' : '😊',
  ':(' : '😞'  
}

message = input ("> ") 
output = converter(message)
print(output)

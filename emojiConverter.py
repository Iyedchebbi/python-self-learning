while (True):
 message = input ("> ")    # im happy :)
 words = message.split (' ') # ["im", "happy", ":)"]
 emojis = {         
    ":)": "😊",
    ":(": "😞"
 }
 output = ""
 for ch in words:
     output+=emojis.get(ch, ch) + " "
 print (output)
  
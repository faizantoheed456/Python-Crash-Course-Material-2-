#Make a list of short text message and pass it to a function , the function should send messages to 
# an empty list and also display the messages after that print out both lists

def send_message(messages , sent_msg):
    """Send the messages to empty list and display each message"""
    while messages:
        msg = messages.pop()
        print(f"-{msg.title()} sent successfully.")
        sent_msg.append(msg)

short_msg = ['to be honest' , 'not gonna lie' , 'by the way']
sent_msg = []
send_message(short_msg[:], sent_msg)
print(short_msg)
print(sent_msg)
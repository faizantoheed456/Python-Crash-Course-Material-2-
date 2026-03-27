#Make a list of short text message and pass it to a function , the function should display the message

def show_message(messages):
    """Displaying the short messages"""
    for msg in messages:
        print(f"-{msg.title()}")
    
short_msg = ['to be honest' , 'not gonna lie' , 'by the way']
show_message(short_msg)
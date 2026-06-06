import pywhatkit as pwk
import time

# Replace with the recipient's phone number (include country code)
phone_number = "+911234567890"  # Example: +911234567890

# Replace with your message
message = "Hello! This is a test message sent using pywhatkit."


# Set the time to send the message (24-hour format)
hour = 17  # Example: 3 PM
minute = 7

# Send the WhatsApp message
pwk.sendwhatmsg(phone_number, message, hour, minute)

def chatbot_reply(message):

    msg = message.lower()

    if "financial" in msg or "fees" in msg:
        return "You can apply for scholarship or fee installment."

    elif "backlog" in msg:
        return "Try attending remedial classes and study groups."

    elif "stress" in msg:
        return "Please contact the student counselling center."

    elif "dropout" in msg:
        return "Before dropping out please meet the academic advisor."

    else:
        return "Please explain your problem clearly. I will try to help."
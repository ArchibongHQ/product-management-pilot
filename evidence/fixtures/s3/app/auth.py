def request_reset(email):
    token = make_token()
    db.reset_tokens.insert(email=email, token=token)
    send_email(email, token)
def use_reset(token, new_password):
    row = db.reset_tokens.find(token=token)
    set_password(row.email, new_password)

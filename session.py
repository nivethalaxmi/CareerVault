# keeps track of who is logged in right now
# yes its a global, easier than passing user everywhere

current_user_id = None
current_username = None


def login_user(uid, uname):
    global current_user_id, current_username
    current_user_id = uid
    current_username = uname


def logout_user():
    global current_user_id, current_username
    current_user_id = None
    current_username = None

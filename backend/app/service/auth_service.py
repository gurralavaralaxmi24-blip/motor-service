from app.repository.admin_repository import get_admin

def login_admin(username, password):
    admin = get_admin(username)
    if admin is None:
        return False
    return admin.password == password
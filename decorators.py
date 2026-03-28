import functools
from errors import AuthError

def log_operation(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        args_formatted = ", ".join(f"{arg}$" for arg in args)
        print(f"[LOG]: running {func.__name__} with arguments {args_formatted}")
        return func(self, *args, **kwargs)
    return wrapper

def require_unlocked(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if not self.is_unlocked:
            raise AuthError("Error. Your wallet is locked.")
        return func(self, *args, **kwargs)
    return wrapper
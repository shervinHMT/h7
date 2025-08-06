from abc import ABC, abstractmethod
class EmailError(Exception):
    def __init__(self, email):
        super().__init__(f"{email} is not a valid email address")
class BaseUser(ABC):
    def __init__(self, email):
        self.email = email
    @abstractmethod
    def get_role(self):
        pass
class ValidationMixin:
    def validate_email(self):
        if "@" not in self.email:
            raise EmailError(self.email)
class AdminUser(BaseUser, ValidationMixin):
    def __init__(self, email):
        super().__init__(email)
        self.validate_email()
    def get_role(self):
        return "Admin"
class CustomUser(BaseUser, ValidationMixin):
    def __init__(self, email):
        super().__init__(email)
        self.validate_email()
    def get_role(self):
        return "Customer"
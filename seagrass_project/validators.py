import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _


class CustomPasswordValidator:
    """
    Custom password validator with enhanced security requirements
    """

    def validate(self, password, user=None):
        """Validate password according to custom rules"""
        errors = []

        # Minimum 12 characters
        if len(password) < 12:
            errors.append(_("This password must contain at least 12 characters."))

        # At least one uppercase letter
        if not re.search(r'[A-Z]', password):
            errors.append(_("This password must contain at least one uppercase letter."))

        # At least one lowercase letter
        if not re.search(r'[a-z]', password):
            errors.append(_("This password must contain at least one lowercase letter."))

        # At least one digit
        if not re.search(r'[0-9]', password):
            errors.append(_("This password must contain at least one digit."))

        # At least one special character
        if not re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/]', password):
            errors.append(_("This password must contain at least one special character."))

        # Check for sequential patterns
        sequential_patterns = [
            r'abc', r'bcd', r'cde', r'def', r'efg', r'fgh', r'ghi', r'hij', r'ijk', r'jkl',
            r'klm', r'lmn', r'mno', r'nop', r'opq', r'pqr', r'qrs', r'rst', r'stu', r'tuv',
            r'uvw', r'vwx', r'wxy', r'xyz', r'012', r'123', r'234', r'345', r'456', r'567',
            r'678', r'789'
        ]
        for pattern in sequential_patterns:
            if re.search(pattern, password.lower()):
                errors.append(_("This password contains sequential patterns."))
                break

        # Check for repeated characters
        if re.search(r'(.)\1{2,}', password):
            errors.append(_("Password cannot contain more than 2 repeated characters in a row."))

        if errors:
            raise ValidationError(errors)

    def get_help_text(self):
        """Return help text for password requirements"""
        return (
            "Your password must contain at least 12 characters, including uppercase and lowercase letters, "
            "numbers, and special characters. Avoid sequential patterns and repeated characters."
        )

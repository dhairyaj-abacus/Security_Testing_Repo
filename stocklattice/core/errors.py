"""Problem types. User-facing messages are generic; details go to logs."""


class NotFound(Exception):
    pass


class Forbidden(Exception):
    pass


class BadInput(Exception):
    pass

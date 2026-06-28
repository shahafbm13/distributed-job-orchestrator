class JobNotFoundError(Exception):
    pass


class InvalidJobTransitionError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)

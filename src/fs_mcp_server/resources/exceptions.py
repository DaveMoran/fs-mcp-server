class PathTraversalError(Exception):
    """Exception raised for attempting to traverse an unallowed path

    Attributes:
      message -- explanation of the error
    """

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(self.message)

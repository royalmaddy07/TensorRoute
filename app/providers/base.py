from abc import ABC, abstractmethod

class BaseProvider(ABC):

    # this class defines a common contract that every provider adapter must follow.
    # Regardless of which provider we are communicating with, TensorRoute will use the same method:
    @abstractmethod
    async def generate(self, prompt : str, model : str) -> str:
        pass
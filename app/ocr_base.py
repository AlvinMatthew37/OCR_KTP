from abc import ABC, abstractmethod

class OCRBase(ABC):
    @abstractmethod
    def read(self, image_path: str) -> dict:
        pass

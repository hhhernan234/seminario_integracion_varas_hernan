# app/domain/services/email_sender_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from abc import ABC, abstractmethod


class EmailSender(ABC):
    @abstractmethod
    def send(self, to: str, subject: str, body: str) -> None: ...

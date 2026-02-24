from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseReporter(ABC):
    """Базовый класс для всех отчетов"""

    @property
    @abstractmethod
    def name(self) -> str:
        """Имя отчета (соответствует параметру --report)"""
        pass

    @property
    @abstractmethod
    def headers(self) -> List[str]:
        """Заголовки таблицы"""
        pass

    @abstractmethod
    def generate(self, data: List[Dict[str, Any]]) -> List[List[Any]]:
        """
        Генерирует отчет из данных

        Args:
            data: список словарей с данными из CSV

        Returns:
            список строк для таблицы (каждая строка - список значений)
        """
        pass
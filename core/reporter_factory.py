from typing import Dict, Type
from reporters.base_reporter import BaseReporter
from reporters.average_gdp_reporter import AverageGDPReporter


class ReporterFactory:
    """Фабрика для создания отчетов"""

    _reporters: Dict[str, Type[BaseReporter]] = {
        'average-gdp': AverageGDPReporter,
    }

    @classmethod
    def create_reporter(cls, report_name: str) -> BaseReporter:
        """
        Создает экземпляр отчета по имени

        Args:
            report_name: имя отчета

        Returns:
            экземпляр отчета

        Raises:
            ValueError: если отчет не найден
        """
        reporter_class = cls._reporters.get(report_name)
        if not reporter_class:
            available = ', '.join(cls._reporters.keys())
            raise ValueError(
                f"Отчет '{report_name}' не поддерживается. "
                f"Доступные отчеты: {available}"
            )
        return reporter_class()

    @classmethod
    def register_reporter(cls, name: str, reporter_class: Type[BaseReporter]) -> None:
        """Регистрирует новый тип отчета"""
        cls._reporters[name] = reporter_class
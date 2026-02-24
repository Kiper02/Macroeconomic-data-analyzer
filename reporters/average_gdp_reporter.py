from collections import defaultdict
from typing import List, Dict, Any
from reporters.base_reporter import BaseReporter


class AverageGDPReporter(BaseReporter):
    """Отчет со средним ВВП по странам"""

    @property
    def name(self) -> str:
        return "average-gdp"

    @property
    def headers(self) -> List[str]:
        return ["Страна", "Средний ВВП (млрд $)"]

    def generate(self, data: List[Dict[str, Any]]) -> List[List[Any]]:
        """
        Считает средний ВВП для каждой страны
        """
        country_gdp = defaultdict(list)

        for row in data:
            if 'country' not in row or 'gdp' not in row:
                continue

            try:
                country = row['country'].strip()
                gdp = float(row['gdp'])
                country_gdp[country].append(gdp)
            except (ValueError, TypeError):
                continue

        results = []
        for country, gdps in country_gdp.items():
            if gdps:
                avg_gdp = sum(gdps) / len(gdps)
                results.append([country, round(avg_gdp, 2)])

        results.sort(key=lambda x: x[1], reverse=True)
        return results
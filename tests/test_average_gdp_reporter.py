import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from reporters.average_gdp_reporter import AverageGDPReporter


class TestAverageGDPReporter:

    def test_name_property(self):
        reporter = AverageGDPReporter()
        assert reporter.name == "average-gdp"

    def test_headers_property(self):
        reporter = AverageGDPReporter()
        assert reporter.headers == ["Страна", "Средний ВВП (млрд $)"]

    def test_generate_with_valid_data(self):
        reporter = AverageGDPReporter()
        data = [
            {'country': 'USA', 'gdp': '25462'},
            {'country': 'USA', 'gdp': '23315'},
            {'country': 'China', 'gdp': '17963'},
            {'country': 'China', 'gdp': '17734'},
        ]

        result = reporter.generate(data)

        assert len(result) == 2
        assert result[0][0] == 'USA'
        assert result[0][1] == pytest.approx(24388.5)
        assert result[1][0] == 'China'
        assert result[1][1] == pytest.approx(17848.5)

    def test_generate_sorts_by_gdp_descending(self):
        reporter = AverageGDPReporter()
        data = [
            {'country': 'Germany', 'gdp': '4000'},
            {'country': 'USA', 'gdp': '30000'},
            {'country': 'France', 'gdp': '2000'},
        ]

        result = reporter.generate(data)

        assert result[0][0] == 'USA'
        assert result[1][0] == 'Germany'
        assert result[2][0] == 'France'

    def test_generate_skips_rows_without_country(self):
        reporter = AverageGDPReporter()
        data = [
            {'country': 'USA', 'gdp': '25462'},
            {'gdp': '23315'},  # Нет страны
            {'country': 'China', 'gdp': '17963'},
        ]

        result = reporter.generate(data)

        assert len(result) == 2
        countries = [row[0] for row in result]
        assert 'USA' in countries
        assert 'China' in countries

    def test_generate_handles_invalid_gdp_values(self):
        reporter = AverageGDPReporter()
        data = [
            {'country': 'USA', 'gdp': '25462'},
            {'country': 'USA', 'gdp': 'invalid'},
            {'country': 'USA', 'gdp': '23315'},
        ]

        result = reporter.generate(data)

        assert len(result) == 1
        usa_row = result[0]
        assert usa_row[0] == 'USA'
        assert usa_row[1] == pytest.approx(24388.5)

    def test_generate_with_empty_data(self):
        reporter = AverageGDPReporter()
        result = reporter.generate([])
        assert result == []
import csv
from typing import List, Dict, Any
from pathlib import Path


class DataLoader:
    """Загрузчик данных из CSV файлов"""

    def __init__(self, delimiter: str = ','):
        self.delimiter = delimiter

    def load_file(self, filepath: str) -> List[Dict[str, Any]]:
        """
        Загружает данные из одного CSV файла

        Args:
            filepath: путь к файлу

        Returns:
            список словарей с данными

        Raises:
            FileNotFoundError: если файл не существует
            csv.Error: если файл поврежден
        """
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"Файл не найден: {filepath}")

        data = []
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f, delimiter=self.delimiter)
            for row in reader:
                cleaned_row = {
                    key.strip(): value.strip()
                    for key, value in row.items()
                    if key and key.strip()
                }
                if cleaned_row:
                    data.append(cleaned_row)

        return data

    def load_files(self, filepaths: List[str]) -> List[Dict[str, Any]]:
        """
        Загружает данные из нескольких файлов

        Args:
            filepaths: список путей к файлам

        Returns:
            объединенный список данных из всех файлов
        """
        all_data = []
        errors = []

        for filepath in filepaths:
            try:
                data = self.load_file(filepath)
                all_data.extend(data)
            except (FileNotFoundError, csv.Error) as e:
                errors.append(f"{filepath}: {e}")

        if errors:
            print("Предупреждения при загрузке файлов:")
            for error in errors:
                print(f"  - {error}")

        return all_data
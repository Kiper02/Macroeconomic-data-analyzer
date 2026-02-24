# Macroeconomic Data Analyzer

Скрипт для анализа макроэкономических данных из CSV файлов.

## Установка

```bash
pip install -r requirements.txt
```

![Пример запуска скрипта](assets/example1.png)


## Пример запуска тестов
```
pytest tests/ -v
```

## Пример покрытия тестами

```
pytest tests/ --cov=. --cov-report=term-missing
```
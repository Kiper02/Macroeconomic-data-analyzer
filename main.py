#!/usr/bin/env python3
import argparse
import sys
from tabulate import tabulate

from core.data_loader import DataLoader
from core.reporter_factory import ReporterFactory


def main():
    parser = argparse.ArgumentParser(
        prog='MacroeconomicAnalyzer',
        description='Анализ макроэкономических данных'
    )
    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='CSV файлы с данными'
    )
    parser.add_argument(
        '--report',
        required=True,
        help='Тип отчета (например, average-gdp)'
    )

    args = parser.parse_args()

    try:
        loader = DataLoader(delimiter=',')
        data = loader.load_files(args.files)

        if not data:
            print("Ошибка: не удалось загрузить данные из файлов")
            sys.exit(1)

        reporter = ReporterFactory.create_reporter(args.report)
        report_data = reporter.generate(data)

        print(tabulate(
            report_data,
            headers=reporter.headers,
            tablefmt='grid',
            floatfmt='.2f'
        ))

    except ValueError as e:
        print(f"Ошибка: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
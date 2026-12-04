"""Organize activities for a school week without storing student data."""

import argparse
from datetime import date
from pathlib import Path
import csv


def weekly_agenda(path, start):
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source)
        if not {"data", "turma", "atividade"}.issubset(rows.fieldnames or []):
            raise ValueError("O CSV precisa das colunas data, turma e atividade.")

        activities = []
        for row in rows:
            try:
                day = date.fromisoformat(row["data"])
                group = row["turma"].strip()
                activity = row["atividade"].strip()
                if not group or not activity:
                    raise ValueError
            except (ValueError, TypeError, AttributeError):
                raise ValueError(f"Linha {rows.line_num} do CSV inválida.") from None
            if 0 <= (day - start).days < 7:
                activities.append((day, group, activity))

    return sorted(activities)


def main():
    parser = argparse.ArgumentParser(description="Mostra as atividades de sete dias.")
    parser.add_argument("csv", type=Path, help="Arquivo de atividades")
    parser.add_argument("--inicio", type=date.fromisoformat, required=True, help="AAAA-MM-DD")
    args = parser.parse_args()
    try:
        agenda = weekly_agenda(args.csv, args.inicio)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Erro: {error}\n")
    for day, group, activity in agenda:
        print(f"{day:%d/%m/%Y} | {group} | {activity}")
    if not agenda:
        print("Nenhuma atividade no período.")


if __name__ == "__main__":
    main()

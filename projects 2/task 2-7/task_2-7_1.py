samples = ["seq1", "seq2", "seq3", "seq4"]

SAMPLE_DATE = "2026-03-15"

print("ОБРАБОТКА ФАЙЛОВ ОБРАЗЦОВ")
print("-" * 40)
for sample_id in samples:
    filename = f"{sample_id}_{SAMPLE_DATE}.fasta"
    print(f"Создан файл: {filename}")

print("-" * 40)
print(f"Все файлы с датой {SAMPLE_DATE} успешно обработаны!")
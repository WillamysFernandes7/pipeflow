import os

# Caminho absoluto para a pasta onde o script está
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FOLDER = os.path.join(BASE_DIR, 'input')
OUTPUT_FOLDER = os.path.join(BASE_DIR, 'output')

# Cria as pastas se não existirem
os.makedirs(INPUT_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def transform(line):
    return line.upper()

def process_file(file_path):
    file_name = os.path.basename(file_path)
    output_file = os.path.join(OUTPUT_FOLDER, f'processed_{file_name}')

    with open(file_path, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
        for line in infile:
            outfile.write(transform(line))

    print(f"[INFO] Processed {file_path} → {output_file}")

def run_pipeline():
    files = [os.path.join(INPUT_FOLDER, f) for f in os.listdir(INPUT_FOLDER) if f.endswith('.csv')]
    if not files:
        print(f"[INFO] Nenhum arquivo CSV encontrado em '{INPUT_FOLDER}'")
    for f in files:
        process_file(f)

if __name__ == "__main__":
    run_pipeline()

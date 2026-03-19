#!/usr/bin/env python3
"""
AJAN 2 - File Processing & Analysis Agent
==========================================
Bu ajan dosya işleme, analiz ve dönüştürme işlemlerini gerçekleştirir.

Özellikler:
- Toplu dosya işleme (batch processing)
- Format dönüştürme (CSV, JSON, XML, Excel)
- Dosya analizi ve istatistikler
- Metin madenciliği ve arama
"""

import os
import json
import csv
import xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime
import hashlib
import mimetypes
import logging
import re
from collections import Counter

# Logging konfigürasyonu
logging.basicConfig(
    level=logging.INFO,
    format='[AJAN-2] %(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'ajan2_log_{datetime.now().strftime("%Y%m%d")}.txt'),
        logging.StreamHandler()
    ]
)

class FileProcessorAgent:
    """Dosya İşleme ve Analiz Ajanı"""

    def __init__(self, working_dir="."):
        self.working_dir = Path(working_dir)
        self.processed_files = []
        logging.info("Ajan-2 başlatıldı: File Processor Agent")

    def scan_directory(self, path=None, extension=None, recursive=True):
        """Dizini tara ve dosyaları listele"""
        target_path = Path(path) if path else self.working_dir

        try:
            if recursive:
                pattern = f"**/*{extension}" if extension else "**/*"
                files = list(target_path.glob(pattern))
            else:
                pattern = f"*{extension}" if extension else "*"
                files = list(target_path.glob(pattern))

            files = [f for f in files if f.is_file()]
            logging.info(f"Found {len(files)} files in {target_path}")
            return files
        except Exception as e:
            logging.error(f"Error scanning directory: {e}")
            return []

    def get_file_info(self, filepath):
        """Dosya bilgilerini al"""
        try:
            path = Path(filepath)
            if not path.exists():
                return None

            stat = path.stat()
            mime_type, _ = mimetypes.guess_type(str(path))

            # Dosya hash'i hesapla
            with open(path, 'rb') as f:
                file_hash = hashlib.md5(f.read()).hexdigest()

            info = {
                'name': path.name,
                'path': str(path.absolute()),
                'size': stat.st_size,
                'size_mb': round(stat.st_size / (1024 * 1024), 2),
                'extension': path.suffix,
                'mime_type': mime_type,
                'created': datetime.fromtimestamp(stat.st_ctime).isoformat(),
                'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                'md5_hash': file_hash
            }

            logging.info(f"File info retrieved: {path.name}")
            return info
        except Exception as e:
            logging.error(f"Error getting file info: {e}")
            return None

    def batch_rename(self, pattern, replacement, directory=None):
        """Toplu dosya yeniden adlandırma"""
        target_dir = Path(directory) if directory else self.working_dir
        renamed = []

        try:
            for file in target_dir.iterdir():
                if file.is_file() and re.search(pattern, file.name):
                    new_name = re.sub(pattern, replacement, file.name)
                    new_path = file.parent / new_name

                    file.rename(new_path)
                    renamed.append({
                        'old': file.name,
                        'new': new_name
                    })
                    logging.info(f"Renamed: {file.name} -> {new_name}")

            logging.info(f"Batch rename completed: {len(renamed)} files")
            return renamed
        except Exception as e:
            logging.error(f"Error in batch rename: {e}")
            return []

    def convert_csv_to_json(self, csv_file, json_file=None):
        """CSV'yi JSON'a dönüştür"""
        try:
            data = []
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data = list(reader)

            if not json_file:
                json_file = Path(csv_file).with_suffix('.json')

            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            logging.info(f"Converted CSV to JSON: {json_file}")
            return json_file
        except Exception as e:
            logging.error(f"Error converting CSV to JSON: {e}")
            return None

    def convert_json_to_csv(self, json_file, csv_file=None):
        """JSON'ı CSV'ye dönüştür"""
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            if not isinstance(data, list):
                data = [data]

            if not csv_file:
                csv_file = Path(json_file).with_suffix('.csv')

            if data:
                keys = data[0].keys()
                with open(csv_file, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=keys)
                    writer.writeheader()
                    writer.writerows(data)

                logging.info(f"Converted JSON to CSV: {csv_file}")
                return csv_file
        except Exception as e:
            logging.error(f"Error converting JSON to CSV: {e}")
            return None

    def analyze_text_file(self, filepath):
        """Metin dosyasını analiz et"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            words = re.findall(r'\b\w+\b', content.lower())

            analysis = {
                'file': Path(filepath).name,
                'total_chars': len(content),
                'total_lines': content.count('\n') + 1,
                'total_words': len(words),
                'unique_words': len(set(words)),
                'avg_word_length': round(sum(len(w) for w in words) / len(words), 2) if words else 0,
                'most_common_words': dict(Counter(words).most_common(10))
            }

            logging.info(f"Text analysis completed: {filepath}")
            return analysis
        except Exception as e:
            logging.error(f"Error analyzing text file: {e}")
            return None

    def search_in_files(self, pattern, directory=None, extension=None):
        """Dosyalarda arama yap"""
        target_dir = Path(directory) if directory else self.working_dir
        results = []

        try:
            files = self.scan_directory(target_dir, extension)

            for file in files:
                try:
                    with open(file, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        matches = re.finditer(pattern, content, re.IGNORECASE)

                        for match in matches:
                            line_num = content[:match.start()].count('\n') + 1
                            results.append({
                                'file': str(file),
                                'line': line_num,
                                'match': match.group(),
                                'context': content[max(0, match.start()-50):match.end()+50]
                            })
                except:
                    continue

            logging.info(f"Search completed: {len(results)} matches found")
            return results
        except Exception as e:
            logging.error(f"Error searching in files: {e}")
            return []

    def merge_files(self, files, output_file):
        """Birden fazla dosyayı birleştir"""
        try:
            with open(output_file, 'w', encoding='utf-8') as outfile:
                for filepath in files:
                    with open(filepath, 'r', encoding='utf-8') as infile:
                        outfile.write(f"\n{'='*60}\n")
                        outfile.write(f"File: {Path(filepath).name}\n")
                        outfile.write(f"{'='*60}\n\n")
                        outfile.write(infile.read())
                        outfile.write("\n\n")

            logging.info(f"Merged {len(files)} files into {output_file}")
            return output_file
        except Exception as e:
            logging.error(f"Error merging files: {e}")
            return None

def main():
    """Ana çalışma fonksiyonu"""
    print("=" * 60)
    print("AJAN-2: File Processing & Analysis Agent")
    print("=" * 60)

    agent = FileProcessorAgent()

    print("\n[1] Dizini tara")
    print("[2] Dosya bilgisi al")
    print("[3] CSV -> JSON dönüştür")
    print("[4] JSON -> CSV dönüştür")
    print("[5] Metin dosyası analizi")
    print("[6] Dosyalarda arama")
    print("[7] Toplu yeniden adlandırma")
    print("[0] Çıkış")

    while True:
        choice = input("\nSeçiminiz: ").strip()

        if choice == "0":
            print("Ajan-2 kapatılıyor...")
            break
        elif choice == "1":
            directory = input("Dizin (boş bırakın = mevcut): ").strip() or None
            extension = input("Uzantı filtresi (örn: .txt, boş = hepsi): ").strip() or None
            files = agent.scan_directory(directory, extension)
            for i, f in enumerate(files[:20], 1):
                print(f"{i}. {f.name}")
        elif choice == "2":
            filepath = input("Dosya yolu: ").strip()
            info = agent.get_file_info(filepath)
            if info:
                print(json.dumps(info, indent=2))
        elif choice == "3":
            csv_file = input("CSV dosyası: ").strip()
            result = agent.convert_csv_to_json(csv_file)
            if result:
                print(f"Dönüştürüldü: {result}")
        elif choice == "4":
            json_file = input("JSON dosyası: ").strip()
            result = agent.convert_json_to_csv(json_file)
            if result:
                print(f"Dönüştürüldü: {result}")
        elif choice == "5":
            filepath = input("Metin dosyası: ").strip()
            analysis = agent.analyze_text_file(filepath)
            if analysis:
                print(json.dumps(analysis, indent=2))
        elif choice == "6":
            pattern = input("Arama deseni (regex): ").strip()
            results = agent.search_in_files(pattern)
            for r in results[:10]:
                print(f"{r['file']}:{r['line']} - {r['match']}")
        elif choice == "7":
            pattern = input("Aranacak desen: ").strip()
            replacement = input("Yeni değer: ").strip()
            renamed = agent.batch_rename(pattern, replacement)
            print(f"{len(renamed)} dosya yeniden adlandırıldı")
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    main()

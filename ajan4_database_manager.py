#!/usr/bin/env python3
"""
AJAN 4 - Database Management Agent
===================================
Bu ajan veritabanı yönetimi, backup, migration ve query işlemlerini gerçekleştirir.

Özellikler:
- SQLite, MySQL, PostgreSQL desteği
- Otomatik backup ve restore
- Query execution ve optimization
- Schema management
- Data migration
"""

import sqlite3
import json
import csv
from datetime import datetime
import logging
import os
from pathlib import Path
import hashlib
import shutil

# Logging konfigürasyonu
logging.basicConfig(
    level=logging.INFO,
    format='[AJAN-4] %(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'ajan4_log_{datetime.now().strftime("%Y%m%d")}.txt'),
        logging.StreamHandler()
    ]
)

class DatabaseManagerAgent:
    """Database Management Ajanı"""

    def __init__(self, db_path=None, db_type='sqlite'):
        self.db_path = db_path
        self.db_type = db_type
        self.connection = None
        self.cursor = None
        logging.info(f"Ajan-4 başlatıldı: Database Manager Agent ({db_type})")

    def connect(self, db_path=None):
        """Veritabanına bağlan"""
        if db_path:
            self.db_path = db_path

        try:
            if self.db_type == 'sqlite':
                self.connection = sqlite3.connect(self.db_path)
                self.connection.row_factory = sqlite3.Row
                self.cursor = self.connection.cursor()
                logging.info(f"Connected to SQLite database: {self.db_path}")
                return True
            else:
                logging.error(f"Database type {self.db_type} not implemented yet")
                return False
        except Exception as e:
            logging.error(f"Connection failed: {e}")
            return False

    def disconnect(self):
        """Bağlantıyı kapat"""
        if self.connection:
            self.connection.close()
            logging.info("Database connection closed")

    def execute_query(self, query, params=None):
        """Query çalıştır"""
        try:
            if not self.connection:
                self.connect()

            start_time = datetime.now()

            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)

            elapsed = (datetime.now() - start_time).total_seconds()

            # SELECT sorgusu ise sonuçları döndür
            if query.strip().upper().startswith('SELECT'):
                results = [dict(row) for row in self.cursor.fetchall()]
                logging.info(f"Query executed: {len(results)} rows returned in {elapsed:.3f}s")
                return results
            else:
                self.connection.commit()
                affected = self.cursor.rowcount
                logging.info(f"Query executed: {affected} rows affected in {elapsed:.3f}s")
                return {'affected_rows': affected, 'elapsed_time': elapsed}

        except Exception as e:
            logging.error(f"Query execution failed: {e}")
            return None

    def get_tables(self):
        """Tüm tabloları listele"""
        try:
            if self.db_type == 'sqlite':
                query = "SELECT name FROM sqlite_master WHERE type='table'"
                results = self.execute_query(query)
                tables = [r['name'] for r in results]
                logging.info(f"Found {len(tables)} tables")
                return tables
        except Exception as e:
            logging.error(f"Error getting tables: {e}")
            return []

    def get_table_schema(self, table_name):
        """Tablo şemasını al"""
        try:
            if self.db_type == 'sqlite':
                query = f"PRAGMA table_info({table_name})"
                results = self.execute_query(query)
                logging.info(f"Retrieved schema for table: {table_name}")
                return results
        except Exception as e:
            logging.error(f"Error getting table schema: {e}")
            return []

    def get_table_count(self, table_name):
        """Tablodaki kayıt sayısı"""
        try:
            query = f"SELECT COUNT(*) as count FROM {table_name}"
            result = self.execute_query(query)
            count = result[0]['count'] if result else 0
            logging.info(f"Table {table_name} has {count} rows")
            return count
        except Exception as e:
            logging.error(f"Error getting table count: {e}")
            return 0

    def export_table_to_csv(self, table_name, output_file=None):
        """Tabloyu CSV'ye export et"""
        try:
            query = f"SELECT * FROM {table_name}"
            data = self.execute_query(query)

            if not data:
                logging.warning(f"No data to export from {table_name}")
                return None

            if not output_file:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_file = f"ajan4_export_{table_name}_{timestamp}.csv"

            keys = data[0].keys()
            with open(output_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=keys)
                writer.writeheader()
                writer.writerows(data)

            logging.info(f"Exported {len(data)} rows to {output_file}")
            return output_file
        except Exception as e:
            logging.error(f"Error exporting table: {e}")
            return None

    def import_csv_to_table(self, csv_file, table_name, create_if_not_exists=True):
        """CSV'den tabloya import et"""
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data = list(reader)

            if not data:
                logging.warning("No data in CSV file")
                return 0

            # Tablo yoksa oluştur
            if create_if_not_exists:
                columns = ', '.join([f"{key} TEXT" for key in data[0].keys()])
                create_query = f"CREATE TABLE IF NOT EXISTS {table_name} ({columns})"
                self.execute_query(create_query)

            # Verileri ekle
            keys = data[0].keys()
            placeholders = ', '.join(['?' for _ in keys])
            insert_query = f"INSERT INTO {table_name} ({', '.join(keys)}) VALUES ({placeholders})"

            inserted = 0
            for row in data:
                values = tuple(row[key] for key in keys)
                result = self.execute_query(insert_query, values)
                if result:
                    inserted += 1

            logging.info(f"Imported {inserted} rows to {table_name}")
            return inserted
        except Exception as e:
            logging.error(f"Error importing CSV: {e}")
            return 0

    def backup_database(self, backup_dir="backups"):
        """Veritabanını backup al"""
        try:
            Path(backup_dir).mkdir(exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            db_name = Path(self.db_path).stem
            backup_file = f"{backup_dir}/{db_name}_backup_{timestamp}.db"

            # SQLite için basit file copy
            if self.db_type == 'sqlite':
                shutil.copy2(self.db_path, backup_file)

                # Checksum hesapla
                with open(backup_file, 'rb') as f:
                    checksum = hashlib.md5(f.read()).hexdigest()

                backup_info = {
                    'timestamp': timestamp,
                    'original_db': self.db_path,
                    'backup_file': backup_file,
                    'size_bytes': os.path.getsize(backup_file),
                    'checksum': checksum
                }

                # Backup bilgisini kaydet
                info_file = f"{backup_file}.json"
                with open(info_file, 'w') as f:
                    json.dump(backup_info, f, indent=2)

                logging.info(f"Database backed up to {backup_file}")
                return backup_file
        except Exception as e:
            logging.error(f"Backup failed: {e}")
            return None

    def restore_database(self, backup_file):
        """Backup'tan restore et"""
        try:
            if not os.path.exists(backup_file):
                logging.error(f"Backup file not found: {backup_file}")
                return False

            # Mevcut veritabanını yedekle
            if os.path.exists(self.db_path):
                safety_backup = f"{self.db_path}.before_restore_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                shutil.copy2(self.db_path, safety_backup)
                logging.info(f"Safety backup created: {safety_backup}")

            # Restore işlemi
            self.disconnect()
            shutil.copy2(backup_file, self.db_path)
            self.connect()

            logging.info(f"Database restored from {backup_file}")
            return True
        except Exception as e:
            logging.error(f"Restore failed: {e}")
            return False

    def analyze_database(self):
        """Veritabanı analizi"""
        try:
            analysis = {
                'database': self.db_path,
                'type': self.db_type,
                'size_mb': round(os.path.getsize(self.db_path) / (1024 * 1024), 2),
                'tables': []
            }

            tables = self.get_tables()

            for table in tables:
                table_info = {
                    'name': table,
                    'row_count': self.get_table_count(table),
                    'columns': len(self.get_table_schema(table))
                }
                analysis['tables'].append(table_info)

            analysis['total_tables'] = len(tables)
            analysis['total_rows'] = sum(t['row_count'] for t in analysis['tables'])

            logging.info("Database analysis completed")
            return analysis
        except Exception as e:
            logging.error(f"Analysis failed: {e}")
            return None

    def optimize_database(self):
        """Veritabanını optimize et"""
        try:
            if self.db_type == 'sqlite':
                self.execute_query("VACUUM")
                self.execute_query("ANALYZE")
                logging.info("Database optimized")
                return True
        except Exception as e:
            logging.error(f"Optimization failed: {e}")
            return False

def main():
    """Ana çalışma fonksiyonu"""
    print("=" * 60)
    print("AJAN-4: Database Management Agent")
    print("=" * 60)

    agent = DatabaseManagerAgent()

    print("\n[1] Veritabanına bağlan")
    print("[2] Query çalıştır")
    print("[3] Tabloları listele")
    print("[4] Tablo şemasını göster")
    print("[5] Tablo -> CSV export")
    print("[6] CSV -> Tablo import")
    print("[7] Veritabanı backup")
    print("[8] Backup'tan restore")
    print("[9] Veritabanı analizi")
    print("[10] Veritabanını optimize et")
    print("[0] Çıkış")

    while True:
        choice = input("\nSeçiminiz: ").strip()

        if choice == "0":
            agent.disconnect()
            print("Ajan-4 kapatılıyor...")
            break
        elif choice == "1":
            db_path = input("Database path: ").strip()
            agent.connect(db_path)
        elif choice == "2":
            query = input("SQL Query: ").strip()
            result = agent.execute_query(query)
            print(json.dumps(result, indent=2)[:1000])
        elif choice == "3":
            tables = agent.get_tables()
            for i, table in enumerate(tables, 1):
                print(f"{i}. {table}")
        elif choice == "4":
            table = input("Tablo adı: ").strip()
            schema = agent.get_table_schema(table)
            print(json.dumps(schema, indent=2))
        elif choice == "5":
            table = input("Tablo adı: ").strip()
            output = agent.export_table_to_csv(table)
            if output:
                print(f"Export edildi: {output}")
        elif choice == "6":
            csv_file = input("CSV dosyası: ").strip()
            table = input("Tablo adı: ").strip()
            count = agent.import_csv_to_table(csv_file, table)
            print(f"{count} kayıt import edildi")
        elif choice == "7":
            backup = agent.backup_database()
            if backup:
                print(f"Backup alındı: {backup}")
        elif choice == "8":
            backup_file = input("Backup dosyası: ").strip()
            success = agent.restore_database(backup_file)
            print("Restore başarılı!" if success else "Restore başarısız!")
        elif choice == "9":
            analysis = agent.analyze_database()
            if analysis:
                print(json.dumps(analysis, indent=2))
        elif choice == "10":
            success = agent.optimize_database()
            print("Optimize başarılı!" if success else "Optimize başarısız!")
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    main()

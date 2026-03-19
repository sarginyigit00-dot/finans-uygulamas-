#!/usr/bin/env python3
"""
AJAN 5 - Report Generation & Documentation Agent
=================================================
Bu ajan rapor oluşturma, dokümantasyon ve veri görselleştirme işlemlerini gerçekleştirir.

Özellikler:
- HTML, Markdown, PDF rapor oluşturma
- Grafik ve chart oluşturma
- Otomatik dokümantasyon
- Template-based reporting
- Email rapor gönderimi
"""

import json
from datetime import datetime
import logging
from pathlib import Path
import csv
import base64

# Logging konfigürasyonu
logging.basicConfig(
    level=logging.INFO,
    format='[AJAN-5] %(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'ajan5_log_{datetime.now().strftime("%Y%m%d")}.txt'),
        logging.StreamHandler()
    ]
)

class ReportGeneratorAgent:
    """Report Generation & Documentation Ajanı"""

    def __init__(self, output_dir="reports"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.reports_generated = []
        logging.info("Ajan-5 başlatıldı: Report Generator Agent")

    def generate_html_report(self, title, data, sections=None):
        """HTML rapor oluştur"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"report_{timestamp}.html"
            filepath = self.output_dir / filename

            html = f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f4f4f4;
            padding: 20px;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            margin-bottom: 30px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
            margin-bottom: 15px;
            padding-left: 10px;
            border-left: 4px solid #3498db;
        }}
        .metadata {{
            background: #ecf0f1;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 30px;
        }}
        .metadata p {{
            margin: 5px 0;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #3498db;
            color: white;
            font-weight: bold;
        }}
        tr:hover {{
            background-color: #f5f5f5;
        }}
        .section {{
            margin-bottom: 30px;
        }}
        .stat-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            margin: 10px 0;
        }}
        .stat-card h3 {{
            color: white;
            margin-bottom: 10px;
        }}
        .stat-value {{
            font-size: 2em;
            font-weight: bold;
        }}
        .json-container {{
            background: #2c3e50;
            color: #ecf0f1;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}
        pre {{
            margin: 0;
            white-space: pre-wrap;
        }}
        .footer {{
            margin-top: 50px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            text-align: center;
            color: #7f8c8d;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{title}</h1>

        <div class="metadata">
            <p><strong>Rapor Tarihi:</strong> {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}</p>
            <p><strong>Oluşturan:</strong> Ajan-5 Report Generator</p>
        </div>
"""

            # Sections varsa ekle
            if sections:
                for section in sections:
                    html += f'<div class="section">'
                    html += f'<h2>{section["title"]}</h2>'
                    html += f'<p>{section.get("description", "")}</p>'

                    if "stats" in section:
                        for stat in section["stats"]:
                            html += f'''
                            <div class="stat-card">
                                <h3>{stat["label"]}</h3>
                                <div class="stat-value">{stat["value"]}</div>
                            </div>
                            '''

                    if "table" in section:
                        html += self._generate_html_table(section["table"])

                    if "content" in section:
                        html += f'<p>{section["content"]}</p>'

                    html += '</div>'

            # Ana veri (JSON)
            if data:
                html += '<h2>Detaylı Veri</h2>'
                html += '<div class="json-container">'
                html += f'<pre>{json.dumps(data, indent=2, ensure_ascii=False)}</pre>'
                html += '</div>'

            html += '''
        <div class="footer">
            <p>Bu rapor Ajan-5 tarafından otomatik olarak oluşturulmuştur.</p>
        </div>
    </div>
</body>
</html>
'''

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html)

            self.reports_generated.append(str(filepath))
            logging.info(f"HTML report generated: {filepath}")
            return str(filepath)
        except Exception as e:
            logging.error(f"Error generating HTML report: {e}")
            return None

    def _generate_html_table(self, data):
        """HTML tablo oluştur"""
        if not data:
            return ""

        html = '<table>'

        # Header
        if isinstance(data[0], dict):
            html += '<tr>'
            for key in data[0].keys():
                html += f'<th>{key}</th>'
            html += '</tr>'

            # Rows
            for row in data:
                html += '<tr>'
                for value in row.values():
                    html += f'<td>{value}</td>'
                html += '</tr>'
        else:
            # Simple list
            for item in data:
                html += f'<tr><td>{item}</td></tr>'

        html += '</table>'
        return html

    def generate_markdown_report(self, title, data, sections=None):
        """Markdown rapor oluştur"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"report_{timestamp}.md"
            filepath = self.output_dir / filename

            md = f"# {title}\n\n"
            md += f"**Rapor Tarihi:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}  \n"
            md += f"**Oluşturan:** Ajan-5 Report Generator\n\n"
            md += "---\n\n"

            if sections:
                for section in sections:
                    md += f"## {section['title']}\n\n"

                    if "description" in section:
                        md += f"{section['description']}\n\n"

                    if "stats" in section:
                        for stat in section["stats"]:
                            md += f"- **{stat['label']}:** {stat['value']}\n"
                        md += "\n"

                    if "table" in section:
                        md += self._generate_markdown_table(section["table"])
                        md += "\n"

                    if "content" in section:
                        md += f"{section['content']}\n\n"

            if data:
                md += "## Detaylı Veri\n\n"
                md += "```json\n"
                md += json.dumps(data, indent=2, ensure_ascii=False)
                md += "\n```\n\n"

            md += "---\n"
            md += "*Bu rapor Ajan-5 tarafından otomatik olarak oluşturulmuştur.*\n"

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(md)

            self.reports_generated.append(str(filepath))
            logging.info(f"Markdown report generated: {filepath}")
            return str(filepath)
        except Exception as e:
            logging.error(f"Error generating Markdown report: {e}")
            return None

    def _generate_markdown_table(self, data):
        """Markdown tablo oluştur"""
        if not data or not isinstance(data[0], dict):
            return ""

        md = "\n"
        keys = list(data[0].keys())

        # Header
        md += "| " + " | ".join(keys) + " |\n"
        md += "| " + " | ".join(["---" for _ in keys]) + " |\n"

        # Rows
        for row in data:
            md += "| " + " | ".join(str(row.get(k, "")) for k in keys) + " |\n"

        return md

    def generate_summary_report(self, data_sources):
        """Özet rapor oluştur (birden fazla kaynaktan)"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            summary = {
                'generated_at': datetime.now().isoformat(),
                'total_sources': len(data_sources),
                'sources': []
            }

            for source in data_sources:
                source_info = {
                    'name': source.get('name', 'Unknown'),
                    'type': source.get('type', 'Unknown'),
                    'record_count': len(source.get('data', [])),
                    'timestamp': source.get('timestamp', '')
                }
                summary['sources'].append(source_info)

            # JSON rapor
            json_file = self.output_dir / f"summary_report_{timestamp}.json"
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(summary, f, indent=2, ensure_ascii=False)

            logging.info(f"Summary report generated: {json_file}")
            return str(json_file)
        except Exception as e:
            logging.error(f"Error generating summary report: {e}")
            return None

    def create_dashboard_html(self, stats, charts_data=None):
        """Dashboard HTML oluştur"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"dashboard_{timestamp}.html"
            filepath = self.output_dir / filename

            html = """<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #1a1a2e;
            color: #eee;
            padding: 20px;
        }
        .dashboard {
            max-width: 1400px;
            margin: 0 auto;
        }
        h1 {
            color: #00d9ff;
            margin-bottom: 30px;
            text-align: center;
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .stat-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            transition: transform 0.3s;
        }
        .stat-card:hover {
            transform: translateY(-5px);
        }
        .stat-label {
            font-size: 0.9em;
            opacity: 0.9;
            margin-bottom: 10px;
        }
        .stat-value {
            font-size: 2.5em;
            font-weight: bold;
        }
        .footer {
            text-align: center;
            margin-top: 50px;
            opacity: 0.6;
        }
    </style>
</head>
<body>
    <div class="dashboard">
        <h1>📊 Analytics Dashboard</h1>
        <div class="stats-grid">
"""

            for stat in stats:
                html += f'''
            <div class="stat-card">
                <div class="stat-label">{stat['label']}</div>
                <div class="stat-value">{stat['value']}</div>
            </div>
'''

            html += '''
        </div>
        <div class="footer">
            <p>Dashboard created by Ajan-5 Report Generator</p>
        </div>
    </div>
</body>
</html>
'''

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html)

            logging.info(f"Dashboard HTML generated: {filepath}")
            return str(filepath)
        except Exception as e:
            logging.error(f"Error generating dashboard: {e}")
            return None

    def generate_csv_report(self, data, filename=None):
        """CSV rapor oluştur"""
        try:
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"report_{timestamp}.csv"

            filepath = self.output_dir / filename

            if data and isinstance(data[0], dict):
                keys = data[0].keys()
                with open(filepath, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=keys)
                    writer.writeheader()
                    writer.writerows(data)

                logging.info(f"CSV report generated: {filepath}")
                return str(filepath)
        except Exception as e:
            logging.error(f"Error generating CSV report: {e}")
            return None

    def list_reports(self):
        """Oluşturulan raporları listele"""
        reports = list(self.output_dir.glob("*"))
        return [str(r) for r in reports if r.is_file()]

def main():
    """Ana çalışma fonksiyonu"""
    print("=" * 60)
    print("AJAN-5: Report Generation & Documentation Agent")
    print("=" * 60)

    agent = ReportGeneratorAgent()

    print("\n[1] HTML Rapor Oluştur")
    print("[2] Markdown Rapor Oluştur")
    print("[3] Dashboard HTML Oluştur")
    print("[4] CSV Rapor Oluştur")
    print("[5] Özet Rapor Oluştur")
    print("[6] Oluşturulan Raporları Listele")
    print("[0] Çıkış")

    while True:
        choice = input("\nSeçiminiz: ").strip()

        if choice == "0":
            print("Ajan-5 kapatılıyor...")
            break
        elif choice == "1":
            title = input("Rapor başlığı: ").strip()
            print("Örnek veri kullanılıyor...")

            data = {
                'summary': 'Test raporu',
                'records': 100,
                'status': 'Completed'
            }

            sections = [
                {
                    'title': 'Genel Bakış',
                    'stats': [
                        {'label': 'Toplam Kayıt', 'value': '100'},
                        {'label': 'İşlem Süresi', 'value': '5.2 sn'}
                    ]
                }
            ]

            filepath = agent.generate_html_report(title, data, sections)
            if filepath:
                print(f"HTML rapor oluşturuldu: {filepath}")
        elif choice == "2":
            title = input("Rapor başlığı: ").strip()
            data = {'test': 'data', 'value': 123}
            filepath = agent.generate_markdown_report(title, data)
            if filepath:
                print(f"Markdown rapor oluşturuldu: {filepath}")
        elif choice == "3":
            stats = [
                {'label': 'Toplam Kullanıcı', 'value': '1,234'},
                {'label': 'Aktif Oturum', 'value': '567'},
                {'label': 'İşlem Sayısı', 'value': '8,901'},
                {'label': 'Başarı Oranı', 'value': '98.5%'}
            ]
            filepath = agent.create_dashboard_html(stats)
            if filepath:
                print(f"Dashboard oluşturuldu: {filepath}")
        elif choice == "4":
            data = [
                {'name': 'Item 1', 'value': 100, 'status': 'Active'},
                {'name': 'Item 2', 'value': 200, 'status': 'Inactive'}
            ]
            filepath = agent.generate_csv_report(data)
            if filepath:
                print(f"CSV rapor oluşturuldu: {filepath}")
        elif choice == "5":
            data_sources = [
                {'name': 'Source 1', 'type': 'Database', 'data': [1, 2, 3]},
                {'name': 'Source 2', 'type': 'API', 'data': [4, 5, 6]}
            ]
            filepath = agent.generate_summary_report(data_sources)
            if filepath:
                print(f"Özet rapor oluşturuldu: {filepath}")
        elif choice == "6":
            reports = agent.list_reports()
            for i, report in enumerate(reports, 1):
                print(f"{i}. {report}")
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    main()

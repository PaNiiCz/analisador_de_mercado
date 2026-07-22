# src/processors/report_generator.py
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime
import os

class ReportGenerator:
    def __init__(self):
        self.wb = None
    
    def create_excel_report(self, dataframes, nome_arquivo):
        """Cria relatório Excel com múltiplas abas"""
        self.wb = Workbook()
        
        # Remove a planilha padrão
        self.wb.remove(self.wb.active)
        
        for nome, df in dataframes.items():
            ws = self.wb.create_sheet(nome)
            
            # Adiciona dados
            for r, row in enumerate(df.values, 2):
                for c, value in enumerate(row, 1):
                    ws.cell(row=r, column=c, value=value)
            
            # Adiciona cabeçalhos
            for c, col in enumerate(df.columns, 1):
                cell = ws.cell(row=1, column=c, value=col)
                cell.font = Font(bold=True, color='FFFFFF')
                cell.fill = PatternFill(start_color='1F4E78', end_color='1F4E78', fill_type='solid')
                cell.alignment = Alignment(horizontal='center')
            
            # Ajusta largura
            for col in ws.columns:
                max_len = 0
                for cell in col:
                    try:
                        max_len = max(max_len, len(str(cell.value)))
                    except:
                        pass
                ws.column_dimensions[col[0].column_letter].width = min(max_len + 2, 40)
        
        # Salva
        os.makedirs('data/reports', exist_ok=True)
        caminho = f'data/reports/{nome_arquivo}'
        self.wb.save(caminho)
        return caminho
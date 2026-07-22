# src/scheduler/job_scheduler.py
import schedule
import time
import logging
from datetime import datetime
import subprocess
import sys
import os

# Configura logging (CORRIGIDO)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/scheduler.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

class JobScheduler:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def gerar_relatorio_diario(self):
        """Gera relatório diário automaticamente"""
        self.logger.info("[RELATORIO] Iniciando relatorio DIARIO...")
        try:
            subprocess.run([sys.executable, 'gerar_relatorio.py'], check=True)
            self.logger.info("[SUCESSO] Relatorio diario gerado com sucesso!")
        except Exception as e:
            self.logger.error(f"[ERRO] Erro no relatorio diario: {e}")
    
    def gerar_relatorio_semanal(self):
        """Gera relatório semanal"""
        self.logger.info("[RELATORIO] Iniciando relatorio SEMANAL...")
        try:
            subprocess.run([sys.executable, 'gerar_relatorio.py'], check=True)
            self.logger.info("[SUCESSO] Relatorio semanal gerado com sucesso!")
        except Exception as e:
            self.logger.error(f"[ERRO] Erro no relatorio semanal: {e}")
    
    def iniciar(self):
        """Inicia o agendador"""
        # Agenda tarefas
        schedule.every().day.at("08:00").do(self.gerar_relatorio_diario)
        schedule.every().monday.at("09:00").do(self.gerar_relatorio_semanal)
        
        self.logger.info("="*60)
        self.logger.info("[AGENDADOR] INICIADO")
        self.logger.info("[AGENDADOR] Relatorio diario: 08:00 todos os dias")
        self.logger.info("[AGENDADOR] Relatorio semanal: 09:00 as segundas")
        self.logger.info("[AGENDADOR] Pressione CTRL+C para parar")
        self.logger.info("="*60)
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)
        except KeyboardInterrupt:
            self.logger.info("[AGENDADOR] Finalizado pelo usuario")

if __name__ == "__main__":
    scheduler = JobScheduler()
    scheduler.iniciar()
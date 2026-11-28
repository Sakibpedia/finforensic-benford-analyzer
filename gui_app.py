"""Desktop GUI launcher for Benford Law Analyzer."""

from finforensic_core.gui import launch
from finforensic_benford_analyzer.benford import analyze

if __name__ == "__main__":
    launch("Benford Law Analyzer", analyze, db_path="finforensic-benford-analyzer-cases.db")

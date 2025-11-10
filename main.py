
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
import sys
from pasien import PasienForm
from Obat import ObatForms
from rekam import RekamForm
from resep import ResepForm
from Laporan import LaporanForms

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        f = QFile("form.ui")
        f.open(QFile.ReadOnly)
        self.ui = loader.load(f, self)
        f.close()

        self.ui.BtnPasien.clicked.connect(self.open_pasien)
        self.ui.BtnRekam.clicked.connect(self.open_rekam)
        self.ui.BtnObat.clicked.connect(self.open_obat)
        self.ui.BtnResep.clicked.connect(self.open_resep)
        self.ui.BtnLaporan.clicked.connect(self.open_laporan)

    def open_pasien(self):
        self.w = PasienForm()
        self.w.show()

    def open_rekam(self):
        self.w = RekamForm()
        self.w.show()

    def open_obat(self):
        self.w = ObatForms()
        self.w.show()

    def open_resep(self):
        self.w = ResepForm()
        self.w.show()

    def open_laporan(self):
        self.w = LaporanForms()
        self.w.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())

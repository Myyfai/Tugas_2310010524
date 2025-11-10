from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_klinik

class LaporanForms(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile("form_laporan.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(file, self)
        self.aksi = crud_klinik()
        file.close()

        self.form.BtnSimpan.clicked.connect(self.simpan)
        self.form.BtnUbah.clicked.connect(self.ubah)
        self.form.BtnHapus.clicked.connect(self.hapus)

    def simpan(self):
        id = self.form.EditIdLaporan.text()
        id_obat = self.form.EditIdObatLaporan.text()
        nm = self.form.EditNamaObatLaporan.text()
        awal = self.form.EditStokAwal.text()
        akhir = self.form.EditStokAkhir.text()
        sts = self.form.EditStatusLaporan.text()
        self.aksi.tambahLaporan(id, id_obat, nm, awal, akhir, sts)

    def ubah(self):
        id = self.form.EditIdLaporan.text()
        id_obat = self.form.EditIdObatLaporan.text()
        nm = self.form.EditNamaObatLaporan.text()
        awal = self.form.EditStokAwal.text()
        akhir = self.form.EditStokAkhir.text()
        sts = self.form.EditStatusLaporan.text()
        self.aksi.ubahLaporan(id, id_obat, nm, awal, akhir, sts)

    def hapus(self):
        id = self.form.EditIdLaporan.text()
        self.aksi.hapusLaporan(id)

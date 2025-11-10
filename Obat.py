from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_klinik

class ObatForms(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile("form_obat.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(file, self)
        self.aksi = crud_klinik()
        file.close()

        self.form.BtnSimpan.clicked.connect(self.simpan)
        self.form.BtnUbah.clicked.connect(self.ubah)
        self.form.BtnHapus.clicked.connect(self.hapus)

    def simpan(self):
        id = self.form.EditIdObat.text()
        kd = self.form.EditKodeObat.text()
        nm = self.form.EditNamaObat.text()
        stn = self.form.EditSatuan.text()
        jml = self.form.EditJumlah.text()
        self.aksi.tambahObat(id, kd, nm, stn, jml)

    def ubah(self):
        id = self.form.EditIdObat.text()
        kd = self.form.EditKodeObat.text()
        nm = self.form.EditNamaObat.text()
        stn = self.form.EditSatuan.text()
        jml = self.form.EditJumlah.text()
        self.aksi.ubahObat(id, kd, nm, stn, jml)

    def hapus(self):
        id = self.form.EditIdObat.text()
        self.aksi.hapusObat(id)

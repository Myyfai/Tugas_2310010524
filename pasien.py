from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_klinik

class PasienForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile("form_pasien.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(file, self)
        self.aksi = crud_klinik()
        file.close()

        self.form.BtnSimpan.clicked.connect(self.simpan)
        self.form.BtnUbah.clicked.connect(self.ubah)
        self.form.BtnHapus.clicked.connect(self.hapus)

    def simpan(self):
        idp = self.form.EditIdPasien.text()
        tgl = self.form.DateHariTanggal.text()
        jk = self.form.ComboJenisKelamin.currentText()
        telp = self.form.EditNoTelepon.text()
        jab = self.form.EditJabatan.text()
        umur = self.form.EditUmur.text()
        self.aksi.tambahPasien(idp, tgl, jk, telp, jab, umur)

    def ubah(self):
        idp = self.form.EditIdPasien.text()
        tgl = self.form.DateHariTanggal.text()
        jk = self.form.ComboJenisKelamin.currentText()
        telp = self.form.EditNoTelepon.text()
        jab = self.form.EditJabatan.text()
        umur = self.form.EditUmur.text()
        self.aksi.ubahPasien(idp, tgl, jk, telp, jab, umur)

    def hapus(self):
        idp = self.form.EditIdPasien.text()
        self.aksi.hapusPasien(idp)

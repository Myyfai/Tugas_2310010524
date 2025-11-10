from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_klinik

class RekamForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile("form_rekam.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(file, self)
        self.aksi = crud_klinik()
        file.close()

        self.form.BtnSimpan.clicked.connect(self.simpan)
        self.form.BtnUbah.clicked.connect(self.ubah)
        self.form.BtnHapus.clicked.connect(self.hapus)

    def simpan(self):
        id = self.form.EditIdRekam.text()
        id_pasien = self.form.EditIdPasienRekam.text()
        kel = self.form.EditKeluhan.toPlainText()
        diag = self.form.EditDiagnosa.toPlainText()
        ten = self.form.EditTensi.text()
        self.aksi.tambahRekam(id, id_pasien, kel, diag, ten)

    def ubah(self):
        id = self.form.EditIdRekam.text()
        id_pasien = self.form.EditIdPasien.text()
        kel = self.form.EditKeluhan.toPlainText()
        diag = self.form.EditDiagnosa.toPlainText()
        ten = self.form.EditTensi.text()
        self.aksi.ubahRekam(id, id_pasien, kel, diag, ten)

    def hapus(self):
        id = self.form.EditIdRekam.text()
        self.aksi.hapusRekam(id)

from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_klinik

class ResepForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile("form_resep.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(file, self)
        self.aksi = crud_klinik()
        file.close()

        self.form.BtnSimpan.clicked.connect(self.simpan)
        self.form.BtnUbah.clicked.connect(self.ubah)
        self.form.BtnHapus.clicked.connect(self.hapus)

    def simpan(self):
        id = self.form.EditIdResep.text()
        id_obat = self.form.EditIdObatResep.text()
        satuan = self.form.EditSatuanResep.text()
        jumlah = self.form.EditJumlahResep.text()
        dosis = self.form.EditDosisResep.text()
        self.aksi.tambahResep(id, id_obat, satuan, jumlah, dosis)

    def ubah(self):
        id = self.form.EditIdResep.text()
        id_obat = self.form.EditIdObat.text()
        satuan = self.form.EditSatuan.text()
        jumlah = self.form.EditJumlah.text()
        dosis = self.form.EditDosis.text()
        self.aksi.ubahResep(id, id_obat, satuan, jumlah, dosis)

    def hapus(self):
        id = self.form.EditIdResep.text()
        self.aksi.hapusResep(id)

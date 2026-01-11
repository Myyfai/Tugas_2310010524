from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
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

        # event
        self.form.BtnSimpan.clicked.connect(self.simpanObat)
        self.form.BtnUbah.clicked.connect(self.ubahObat)
        self.form.BtnHapus.clicked.connect(self.hapusObat)
        self.form.lineCari.textChanged.connect(self.cariDataObat)
        self.form.btnCetak.clicked.connect(self.laporanObat)

        self.tampilDataObat()


    def simpanObat(self):
        if not self.form.EditIdObat.text().strip():
            QMessageBox.information(None, "Informasi", "ID Obat belum diisi")
            self.form.EditIdObat.setFocus()

        elif not self.form.EditKodeObat.text().strip():
            QMessageBox.information(None, "Informasi", "Kode Obat belum diisi")
            self.form.EditKodeObat.setFocus()

        elif not self.form.EditNamaObat.text().strip():
            QMessageBox.information(None, "Informasi", "Nama Obat belum diisi")
            self.form.EditNamaObat.setFocus()

        else:
            ido = self.form.EditIdObat.text()
            kd = self.form.EditKodeObat.text()
            nm = self.form.EditNamaObat.text()
            stn = self.form.EditSatuan.text()
            jml = self.form.EditJumlah.text()

            self.aksi.tambahObat(ido, kd, nm, stn, jml)
            self.tampilDataObat()
            QMessageBox.information(None, "Informasi", "Data obat berhasil disimpan")

    def ubahObat(self):
        ido = self.form.EditIdObat.text()
        if not ido:
            QMessageBox.warning(None, "Peringatan", "Pilih data yang akan diubah")
            return

        kd = self.form.EditKodeObat.text()
        nm = self.form.EditNamaObat.text()
        stn = self.form.EditSatuan.text()
        jml = self.form.EditJumlah.text()

        self.aksi.ubahObat(ido, kd, nm, stn, jml)
        self.tampilDataObat()
        QMessageBox.information(None, "Informasi", "Data obat berhasil diubah")


    def hapusObat(self):
        pesan = QMessageBox.information(
            None,
            "Informasi",
            "Apakah yakin menghapus data obat ini?",
            QMessageBox.Yes | QMessageBox.No
        )

        if pesan == QMessageBox.Yes:
            ido = self.form.EditIdObat.text()
            self.aksi.hapusObat(ido)
            self.tampilDataObat()

    def tampilDataObat(self):
        self.form.tblObat.setRowCount(0)
        data = self.aksi.dataObat()

        for i, row in enumerate(data):
            self.form.tblObat.insertRow(i)
            self.form.tblObat.setItem(i, 0, QTableWidgetItem(str(row["id_obat"])))
            self.form.tblObat.setItem(i, 1, QTableWidgetItem(str(row["kode_obat"])))
            self.form.tblObat.setItem(i, 2, QTableWidgetItem(str(row["nama_obat"])))
            self.form.tblObat.setItem(i, 3, QTableWidgetItem(str(row["satuan"])))
            self.form.tblObat.setItem(i, 4, QTableWidgetItem(str(row["jumlah"])))

    def cariDataObat(self):
        keyword = self.form.lineCari.text()
        self.form.tblObat.setRowCount(0)
        data = self.aksi.filterObat(keyword)

        for i, row in enumerate(data):
            self.form.tblObat.insertRow(i)
            self.form.tblObat.setItem(i, 0, QTableWidgetItem(str(row["id_obat"])))
            self.form.tblObat.setItem(i, 1, QTableWidgetItem(str(row["kode_obat"])))
            self.form.tblObat.setItem(i, 2, QTableWidgetItem(str(row["nama_obat"])))
            self.form.tblObat.setItem(i, 3, QTableWidgetItem(str(row["satuan"])))
            self.form.tblObat.setItem(i, 4, QTableWidgetItem(str(row["jumlah"])))

    def laporanObat(self):
        filter = self.form.comboFilter.currentText()

        if filter == "Semua":
            self.aksi.cetakObat()
        else:
            if not self.form.txtJumlah.text().strip():
                QMessageBox.warning(None, "Peringatan", "Isi jumlah terlebih dahulu")
                return

            try:
                jumlah = int(self.form.txtJumlah.text())
            except ValueError:
                QMessageBox.warning(None, "Peringatan", "Jumlah harus berupa angka")
                return

            self.aksi.cetakFilterObat(jumlah)


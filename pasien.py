# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_klinik


class PasienForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # load ui
        filenya = QFile("form_pasien.ui")
        filenya.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.form = loader.load(filenya, self)
        filenya.close()

        # aksi crud
        self.aksi = crud_klinik()

        # event
        self.form.BtnSimpan.clicked.connect(self.simpanPasien)
        self.form.BtnUbah.clicked.connect(self.ubahPasien)
        self.form.BtnHapus.clicked.connect(self.hapusPasien)
        self.form.lineCari.textChanged.connect(self.cariDataPasien)
        self.form.btnCetak.clicked.connect(self.laporanPasien)
        self.tampilDataPasien()

    # ================== CRUD ==================

    def simpanPasien(self):
        if not self.form.EditIdPasien.text().strip():
            QMessageBox.information(None, "Informasi", "ID Pasien belum diisi")
            self.form.EditIdPasien.setFocus()
        elif not self.form.EditNoTelepon.text().strip():
            QMessageBox.information(None, "Informasi", "No Telepon belum diisi")
            self.form.EditNoTelepon.setFocus()
        else:
            idp = self.form.EditIdPasien.text()
            tgl = self.form.DateHariTanggal.text()
            jk = self.form.ComboJenisKelamin.currentText()
            telp = self.form.EditNoTelepon.text()
            jab = self.form.EditJabatan.text()
            umur = self.form.EditUmur.text()

            self.aksi.tambahPasien(idp, tgl, jk, telp, jab, umur)
            self.tampilDataPasien()
            QMessageBox.information(None, "Informasi", "Data pasien berhasil disimpan")

    def ubahPasien(self):
        idp = self.form.EditIdPasien.text()
        if not idp:
            QMessageBox.warning(None, "Peringatan", "Pilih data yang akan diubah")
            return

        tgl = self.form.DateHariTanggal.text()
        jk = self.form.ComboJenisKelamin.currentText()
        telp = self.form.EditNoTelepon.text()
        jab = self.form.EditJabatan.text()
        umur = self.form.EditUmur.text()

        self.aksi.ubahPasien(idp, tgl, jk, telp, jab, umur)
        self.tampilDataPasien()
        QMessageBox.information(None, "Informasi", "Data pasien berhasil diubah")

    def hapusPasien(self):
        pesan = QMessageBox.information(
            None,
            "Informasi",
            "Apakah yakin menghapus data pasien ini?",
            QMessageBox.Yes | QMessageBox.No
        )

        if pesan == QMessageBox.Yes:
            idp = self.form.EditIdPasien.text()
            self.aksi.hapusPasien(idp)
            self.tampilDataPasien()
        else:
            pass

    # ================== TAMPIL DATA ==================

    def tampilDataPasien(self):
        self.form.tblPasien.setRowCount(0)
        data = self.aksi.dataPasien()

        for i, row in enumerate(data):
            self.form.tblPasien.insertRow(i)
            self.form.tblPasien.setItem(i, 0, QTableWidgetItem(str(row["id_pasien"])))
            self.form.tblPasien.setItem(i, 1, QTableWidgetItem(str(row["hari_tanggal"])))
            self.form.tblPasien.setItem(i, 2, QTableWidgetItem(str(row["jenis_kelamin"])))
            self.form.tblPasien.setItem(i, 3, QTableWidgetItem(str(row["no_telepon"])))
            self.form.tblPasien.setItem(i, 4, QTableWidgetItem(str(row["jabatan"])))
            self.form.tblPasien.setItem(i, 5, QTableWidgetItem(str(row["umur"])))

    def cariDataPasien(self):
        keyword = self.form.lineCari.text()
        self.form.tblPasien.setRowCount(0)
        data = self.aksi.filterPasien(keyword)

        for i, row in enumerate(data):
            self.form.tblPasien.insertRow(i)
            self.form.tblPasien.setItem(i, 0, QTableWidgetItem(str(row["id_pasien"])))
            self.form.tblPasien.setItem(i, 1, QTableWidgetItem(str(row["hari_tanggal"])))
            self.form.tblPasien.setItem(i, 2, QTableWidgetItem(str(row["jenis_kelamin"])))
            self.form.tblPasien.setItem(i, 3, QTableWidgetItem(str(row["no_telepon"])))
            self.form.tblPasien.setItem(i, 4, QTableWidgetItem(str(row["jabatan"])))
            self.form.tblPasien.setItem(i, 5, QTableWidgetItem(str(row["umur"])))

    def laporanPasien(self):
        filter = self.form.comboFilter.currentText()

        if filter == "Semua":
            self.aksi.cetakPasien()
        else:
            jk = self.form.txtJenisKelamin.text()
            if not jk:
                QMessageBox.warning(None, "Peringatan", "Isi jenis kelamin terlebih dahulu")
                return
            self.aksi.cetakFilterPasien(jk)


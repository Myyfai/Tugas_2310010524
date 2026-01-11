# This Python file uses the following encoding: utf-8
import mysql.connector
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


class crud_klinik:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='db_2310010524'
        )

    # ================= CRUD =================

    def tambahPasien(self, idp, tgl, jk, telp, jab, umr):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "INSERT INTO data_pasien "
            "(id_pasien, hari_tanggal, jenis_kelamin, no_telepon, jabatan, umur) "
            "VALUES (%s,%s,%s,%s,%s,%s)",
            (idp, tgl, jk, telp, jab, umr)
        )
        self.koneksi.commit()
        aksi.close()

    def ubahPasien(self, idp, tgl, jk, telp, jab, umr):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "UPDATE data_pasien SET "
            "hari_tanggal=%s, jenis_kelamin=%s, no_telepon=%s, "
            "jabatan=%s, umur=%s WHERE id_pasien=%s",
            (tgl, jk, telp, jab, umr, idp)
        )
        self.koneksi.commit()
        aksi.close()

    def hapusPasien(self, idp):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "DELETE FROM data_pasien WHERE id_pasien=%s",
            (idp,)
        )
        self.koneksi.commit()
        aksi.close()

    # ================= AMBIL DATA =================

    def dataPasien(self):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute(
            "SELECT * FROM data_pasien ORDER BY id_pasien ASC"
        )
        return aksi.fetchall()

    def filterPasien(self, cari):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute(
            "SELECT * FROM data_pasien "
            "WHERE id_pasien LIKE %s "
            "OR jenis_kelamin LIKE %s "
            "OR jabatan LIKE %s",
            (f"%{cari}%", f"%{cari}%", f"%{cari}%")
        )
        return aksi.fetchall()

    # ================= LAPORAN =================

    def cetakPasien(self):
        aksi = self.koneksi.cursor()
        aksi.execute("SELECT * FROM data_pasien")
        data = aksi.fetchall()

        barisData = [
            ["ID Pasien", "Tanggal", "Jenis Kelamin",
             "No Telepon", "Jabatan", "Umur"]
        ] + list(data)

        fileLaporan = "Laporan Pasien.pdf"
        pdf = SimpleDocTemplate(fileLaporan, pagesize=A4)

        tabel = Table(
            barisData,
            colWidths=[60, 80, 90, 90, 100, 50]
        )

        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        pdf.build([tabel])

    def cetakFilterPasien(self, cari):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "SELECT * FROM data_pasien WHERE jenis_kelamin = %s",
            (cari,)
        )
        data = aksi.fetchall()

        barisData = [
            ["ID Pasien", "Tanggal", "Jenis Kelamin",
             "No Telepon", "Jabatan", "Umur"]
        ] + list(data)

        fileLaporan = "Laporan Pasien.pdf"
        pdf = SimpleDocTemplate(fileLaporan, pagesize=A4)

        tabel = Table(
            barisData,
            colWidths=[60, 80, 90, 90, 100, 50]
        )

        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        pdf.build([tabel])


    # ================= CRUD =================

    def tambahObat(self, ido, kd, nm, stn, jml):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "INSERT INTO obat "
            "(id_obat, kode_obat, nama_obat, satuan, jumlah) "
            "VALUES (%s,%s,%s,%s,%s)",
            (ido, kd, nm, stn, jml)
        )
        self.koneksi.commit()
        aksi.close()


    def ubahObat(self, ido, kd, nm, stn, jml):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "UPDATE obat SET "
            "kode_obat=%s, nama_obat=%s, satuan=%s, jumlah=%s "
            "WHERE id_obat=%s",
            (kd, nm, stn, jml, ido)
        )
        self.koneksi.commit()
        aksi.close()


    def hapusObat(self, ido):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "DELETE FROM obat WHERE id_obat=%s",
            (ido,)
        )
        self.koneksi.commit()
        aksi.close()

    # ================= AMBIL DATA =================

    def dataObat(self):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute(
            "SELECT * FROM obat ORDER BY id_obat ASC"
        )
        return aksi.fetchall()


    def filterObat(self, cari):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute(
            "SELECT * FROM obat "
            "WHERE id_obat LIKE %s "
            "OR kode_obat LIKE %s "
            "OR nama_obat LIKE %s",
            (f"%{cari}%", f"%{cari}%", f"%{cari}%")
        )
        return aksi.fetchall()

    # ================= LAPORAN =================

    def cetakObat(self):
        aksi = self.koneksi.cursor()
        aksi.execute("SELECT * FROM obat")
        data = aksi.fetchall()

        barisData = [
            ["ID Obat", "Kode Obat", "Nama Obat", "Satuan", "Jumlah"]
        ] + list(data)

        fileLaporan = "Laporan Obat.pdf"
        pdf = SimpleDocTemplate(fileLaporan, pagesize=A4)

        tabel = Table(
            barisData,
            colWidths=[60, 80, 140, 80, 60]
        )

        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        pdf.build([tabel])


    def cetakFilterObat(self, jumlah):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "SELECT * FROM obat WHERE jumlah <= %s",
            (jumlah,)
        )
        data = aksi.fetchall()

        barisData = [
            ["ID Obat", "Kode Obat", "Nama Obat", "Satuan", "Jumlah"]
        ] + list(data)

        fileLaporan = "Laporan Obat.pdf"
        pdf = SimpleDocTemplate(fileLaporan, pagesize=A4)

        tabel = Table(
            barisData,
            colWidths=[60, 80, 140, 80, 60]
        )

        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        pdf.build([tabel])


    # ===== REKAM MEDIS =====    
    def tambahRekam(self, idr, id_pasien, kel, diag, ten):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "INSERT INTO rekam_medis "
            "(id_rekam_medis, id_pasien, keluhan, diagnosa, tensi) "
            "VALUES (%s,%s,%s,%s,%s)",
            (idr, id_pasien, kel, diag, ten)
        )
        self.koneksi.commit()
        aksi.close()


    def ubahRekam(self, idr, id_pasien, kel, diag, ten):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "UPDATE rekam_medis SET "
            "id_pasien=%s, keluhan=%s, diagnosa=%s, tensi=%s "
            "WHERE id_rekam_medis=%s",
            (id_pasien, kel, diag, ten, idr)
        )
        self.koneksi.commit()
        aksi.close()


    def hapusRekam(self, idr):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "DELETE FROM rekam_medis WHERE id_rekam_medis=%s",
            (idr,)
        )
        self.koneksi.commit()
        aksi.close()

    # ================= AMBIL DATA =================

    def dataRekam(self):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute(
            "SELECT * FROM rekam_medis ORDER BY id_rekam_medis ASC"
        )
        return aksi.fetchall()


    def filterRekam(self, cari):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute(
            "SELECT * FROM rekam_medis "
            "WHERE id_rekam_medis LIKE %s "
            "OR id_pasien LIKE %s "
            "OR tensi LIKE %s",
            (f"%{cari}%", f"%{cari}%", f"%{cari}%")
        )
        return aksi.fetchall()

    # ================= LAPORAN =================

    def cetakRekam(self):
        aksi = self.koneksi.cursor()
        aksi.execute("SELECT * FROM rekam_medis")
        data = aksi.fetchall()

        styles = getSampleStyleSheet()
        isi = [
            ["ID Rekam", "ID Pasien", "Keluhan", "Diagnosa", "Tensi"]
        ]

        for row in data:
            isi.append([
                row[0],
                row[1],
                Paragraph(row[2], styles["Normal"]),
                Paragraph(row[3], styles["Normal"]),
                row[4],
            ])

        pdf = SimpleDocTemplate("Laporan Rekam Medis.pdf", pagesize=A4)

        tabel = Table(
            isi,
            colWidths=[50, 50, 160, 160, 70]
        )

        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("ALIGN", (0, 0), (-1, 1), "CENTER"),
        ]))

        pdf.build([tabel])



    def cetakFilterRekam(self, tensi):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "SELECT * FROM rekam_medis WHERE tensi = %s",
            (tensi,)
        )
        data = aksi.fetchall()

        barisData = [
            ["ID Rekam", "ID Pasien", "Keluhan", "Diagnosa", "Tensi"]
        ] + list(data)

        pdf = SimpleDocTemplate("Laporan Rekam Medis.pdf", pagesize=A4)
        tabel = Table(barisData, colWidths=[60, 60, 140, 140, 60])
        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ]))
        pdf.build([tabel])


    # ===== RESEP OBAT =====    
    def tambahResep(self, idr, id_obat, satuan, jumlah, dosis):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "INSERT INTO resep_obat "
            "(id_resep_obat, id_obat, satuan, jumlah, dosis) "
            "VALUES (%s,%s,%s,%s,%s)",
            (idr, id_obat, satuan, jumlah, dosis)
        )
        self.koneksi.commit()
        aksi.close()


    def ubahResep(self, idr, id_obat, satuan, jumlah, dosis):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "UPDATE resep_obat SET "
            "id_obat=%s, satuan=%s, jumlah=%s, dosis=%s "
            "WHERE id_resep_obat=%s",
            (id_obat, satuan, jumlah, dosis, idr)
        )
        self.koneksi.commit()
        aksi.close()


    def hapusResep(self, idr):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "DELETE FROM resep_obat WHERE id_resep_obat=%s",
            (idr,)
        )
        self.koneksi.commit()
        aksi.close()

    # ================= AMBIL DATA =================

    def dataResep(self):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute(
            "SELECT * FROM resep_obat ORDER BY id_resep_obat ASC"
        )
        return aksi.fetchall()


    def filterResep(self, cari):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute(
            "SELECT * FROM resep_obat "
            "WHERE id_resep_obat LIKE %s "
            "OR id_obat LIKE %s "
            "OR satuan LIKE %s",
            (f"%{cari}%", f"%{cari}%", f"%{cari}%")
        )
        return aksi.fetchall()

    # ================= LAPORAN =================

    def cetakResep(self):
        aksi = self.koneksi.cursor()
        aksi.execute("SELECT * FROM resep_obat")
        data = aksi.fetchall()

        barisData = [
            ["ID Resep", "ID Obat", "Satuan", "Jumlah", "Dosis"]
        ] + list(data)

        fileLaporan = "Laporan Resep.pdf"
        pdf = SimpleDocTemplate(fileLaporan, pagesize=A4)

        tabel = Table(
            barisData,
            colWidths=[60, 60, 80, 60, 120]
        )

        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        pdf.build([tabel])


    def cetakFilterResep(self, satuan):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "SELECT * FROM resep_obat WHERE satuan = %s",
            (satuan,)
        )
        data = aksi.fetchall()

        barisData = [
            ["ID Resep", "ID Obat", "Satuan", "Jumlah", "Dosis"]
        ] + list(data)

        fileLaporan = "Laporan Resep.pdf"
        pdf = SimpleDocTemplate(fileLaporan, pagesize=A4)

        tabel = Table(
            barisData,
            colWidths=[60, 60, 80, 60, 120]
        )

        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        pdf.build([tabel])


    # ===== LAPORAN =====
    def tambahLaporan(self, idl, id_obat, nm, awal, akhir, sts):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "INSERT INTO laporan "
            "(id_laporan, id_obat, nama_obat, stok_awal, stok_akhir, status) "
            "VALUES (%s,%s,%s,%s,%s,%s)",
            (idl, id_obat, nm, awal, akhir, sts)
        )
        self.koneksi.commit()
        aksi.close()


    def ubahLaporan(self, idl, id_obat, nm, awal, akhir, sts):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "UPDATE laporan SET "
            "id_obat=%s, nama_obat=%s, stok_awal=%s, stok_akhir=%s, status=%s "
            "WHERE id_laporan=%s",
            (id_obat, nm, awal, akhir, sts, idl)
        )
        self.koneksi.commit()
        aksi.close()


    def hapusLaporan(self, idl):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "DELETE FROM laporan WHERE id_laporan=%s",
            (idl,)
        )
        self.koneksi.commit()
        aksi.close()


    def dataLaporan(self):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute("SELECT * FROM laporan ORDER BY id_laporan ASC")
        return aksi.fetchall()


    def filterLaporan(self, cari):
        aksi = self.koneksi.cursor(dictionary=True)
        aksi.execute(
            "SELECT * FROM laporan "
            "WHERE id_laporan LIKE %s "
            "OR nama_obat LIKE %s "
            "OR status LIKE %s",
            (f"%{cari}%", f"%{cari}%", f"%{cari}%")
        )
        return aksi.fetchall()

    def cetakLaporan(self):
        aksi = self.koneksi.cursor()
        aksi.execute("SELECT * FROM laporan")
        data = aksi.fetchall()

        barisData = [
            ["ID Laporan", "ID Obat", "Nama Obat",
             "Stok Awal", "Stok Akhir", "Status"]
        ] + list(data)

        fileLaporan = "Laporan Stok Obat.pdf"
        pdf = SimpleDocTemplate(fileLaporan, pagesize=A4)

        tabel = Table(
            barisData,
            colWidths=[60, 60, 150, 60, 60, 80]
        )

        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        pdf.build([tabel])
        aksi.close()

    def cetakFilterLaporan(self, status):
        aksi = self.koneksi.cursor()
        aksi.execute(
            "SELECT * FROM laporan_obat WHERE status = %s",
            (status,)
        )
        data = aksi.fetchall()

        barisData = [
            ["ID Laporan", "ID Obat", "Nama Obat",
             "Stok Awal", "Stok Akhir", "Status"]
        ] + list(data)

        fileLaporan = "Laporan Stok Obat.pdf"
        pdf = SimpleDocTemplate(fileLaporan, pagesize=A4)

        tabel = Table(
            barisData,
            colWidths=[60, 60, 150, 60, 60, 80]
        )

        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        pdf.build([tabel])
        aksi.close()

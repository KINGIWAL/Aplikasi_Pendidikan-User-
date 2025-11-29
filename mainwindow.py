# This Python file uses the following encoding: utf-8
import sys
import os
import socket

from zeroconf import Zeroconf, ServiceBrowser, ServiceStateChange
from functools import partial
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QMessageBox,QWidget, QVBoxLayout, QLabel, QScrollArea,QHBoxLayout,QButtonGroup, QRadioButton
from PySide6.QtCore import Qt
from datetime import datetime

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form_main.ui -o ui_form_main.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_form_main import Ui_MainWindow
from pymongo import MongoClient

import mysql.connector

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        # untuk membantu koneksi mongoDB menggunakan mDNS karena tidak cukup cuma dengan bonjour
        self.zeroconf = Zeroconf()
        self.username = None
        self.soal = None
        self.waktu_menjawab = None
        self.nilai_soal = None

        if getattr(sys, 'frozen', False):
            # Jika dijalankan dari file .exe
            base_folder = os.path.dirname(sys.executable)
        else:
            # Jika dijalankan dari source .py
            base_folder = os.path.dirname(__file__)

        #Menggabungkan path dengan nama yang dikehendaki
        self.folder_catatan = os.path.join(base_folder, "catatan")
        # Cek apakah ada folder catatan
        if not os.path.exists(self.folder_catatan):
            os.makedirs(self.folder_catatan)
            print("Folder 'catatan' berhasil dibuat.")
        else:
            print("Folder 'catatan' sudah ada.")

        #koneksi Mysql
        try:
            self.conn = mysql.connector.connect(
                host="LAPTOP-KINGIWAL.local",
                user="myuser",
                password="muhammadilham2372005",
                database="myapp"
            )

            if self.conn.is_connected():
                print(" Koneksi ke database berhasil!")
        except mysql.connector.Error as err:
            print(f" Gagal koneksi: {err}")


        self.browser = ServiceBrowser(self.zeroconf, "_mongodb._tcp.local.", handlers=[self.on_service_state_change])
        #koneksi Database mongodb
        try:
            ip = socket.gethostbyname("LAPTOP-KINGIWAL.local")
            self.client = MongoClient(f"mongodb://{ip}:27017/", serverSelectionTimeoutMS=5000)
            print("MongoDB berhasil terhubung!")
            self.db = self.client["Aplikasi_Pendidikan"]
            self.koleksi = self.db["Kumpulan_Materi"]
            self.koleksi_Soal = self.db["Kumpulan_Soal"]
        except Exception as e:
            print(f"MongoDB gagal: {e}")
            self.db = None
            self.koleksi = None 
            self.koleksi_Soal = None 

# MASALAH MALAM TADI SAMPAI KONEKSI DATABASE 

        # #Halaman yang paling pertama kali dibuka
        self.ui.stackedWidget_Utama.setCurrentWidget(self.ui.Page_Login)

        #Perpindahan halaman
        self.ui.btnDaftar.clicked.connect(self.bukaPageDaftar)

        #Input ke database
        self.ui.btnRegister.clicked.connect(self.simpanData)

        #Login
        self.ui.btnLogin.clicked.connect(self.loginUser)

        #kembali kehalaman login
        self.ui.btnKembali.clicked.connect(self.kembaliPageLogin)

        #Membuka halaman beranda dengan button sidebar
        self.ui.btnBeranda1.clicked.connect(partial(self.bukaPage, "Beranda"))

        #Membukan halaman materi dengan button sidebar
        self.ui.btnMateri1.clicked.connect(partial(self.bukaPage, "Materi"))

        #Membukan halaman tambah catatan
        self.ui.btnTambahCatatan.clicked.connect(partial(self.TambahCatatan))


        #Membukan halaman Catatan dengan button sidebar
        self.ui.btnCatatan1.clicked.connect(partial(self.bukaPage, "Catatan"))

        #Membukan halaman Quis dengan button sidebar
        self.ui.btnQuis.clicked.connect(partial(self.bukaPage, "Quis"))

        #Menampilkan nama Folder materi di sidebar kiri untuk halaman materi
        self.loadFolderButtons()

        #Menampilkan List Catatan
        self.ui.btnCatatan1.clicked.connect(self.TampilkanListCatatan)

        #Memasukkan catatan
        self.ui.btn_Simpan_Catatan_dan_edit.clicked.connect(self.onSimpanCatatanBaru)

        #Logout
        self.ui.btn_Logout1.clicked.connect(self.Logout)



    def on_service_state_change(self,zeroconf, service_type, name, state_change):
        if state_change is ServiceStateChange.Added:
            info = zeroconf.get_service_info(service_type, name)
            if info:
                print(f"Service {name} ditemukan di {socket.inet_ntoa(info.addresses[0])}")

        #Tombol Logout
    def Logout(self):

        asking = QMessageBox.question(self,"konfirmasi","Anda yakin ingin logout?",QMessageBox.Yes|QMessageBox.No)
        if asking == QMessageBox.Yes:
            self.ui.stackedWidget_Utama.setCurrentWidget(self.ui.Page_Login)
            self.ui.lineEdit_LoginPassword.clear()
            self.ui.lineEdit_LoginUsername.clear()




    def HapusCatatan(self):
        self.ui.judul_input.clear()
        self.ui.editor.clear()

    def HapusFileCatatan(self,path):
        #Untuk mengambil nama file dari path
        nama_file = os.path.basename(path)

        if os.path.exists(path):
            asking = QMessageBox.question(self,"konfirmasi",f"Yakin ingin menghapus'{nama_file}'",QMessageBox.Yes|QMessageBox.No)
            if asking == QMessageBox.Yes:
                try:
                    os.remove(path)
                    self.TampilkanListCatatan()
                    # Digunakan untuk reload Page_Catatan
                    self.HapusCatatan()
                except Exception as e:
                    QMessageBox.critical(self, "Gagal", f"Error saat menghapus: {str(e)}")
            else:
                QMessageBox.information(self, "Dibatalkan", "Penghapusan dibatalkan oleh pengguna.")

        else:
            QMessageBox.warning(self, "Gagal", "File tidak ditemukan.")



    def onSimpanCatatanBaru(self):
        judul = self.ui.judul_input.text()
        isi = self.ui.editor.toPlainText()
        self.SimpanCatatanBaru(judul, isi)

    #Simpan Catatan
    def SimpanCatatanBaru(self, judul_baru, isi_baru):
        # Buat path dulu
        path = os.path.join(self.folder_catatan, f"{judul_baru}.txt")

        #Judul tidak boleh kosong
        if not judul_baru.strip():
            QMessageBox.warning(self, "Gagal", "Judul tidak boleh kosong.")
            return

        # Baru cek apakah file sudah ada
        if os.path.exists(path):
            QMessageBox.warning(self, "Gagal", "Nama file sudah ada, ganti dengan nama lain.")
            return

        # Simpan isi ke file
        with open(path, "w", encoding="utf-8") as file:
            file.write(isi_baru)
        #Untuk mengclear field
        self.ui.judul_input.clear()
        self.ui.editor.clear()
        #Alternatif untuk mereload sidebar
        self.TampilkanListCatatan()

        QMessageBox.information(self, "Berhasil", "Catatan berhasil disimpan.")


    #Menampilkan List Catatan
    def TampilkanListCatatan(self):

        layout = self.ui.verticalLayout_Catatan

        # Bersihkan layout dulu
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)


        # Loop semua file .txt
        for nama_file in os.listdir(self.folder_catatan):
            if nama_file.endswith(".txt"):
                nama_catatan = os.path.splitext(nama_file)[0]  # hapus .txt
                path_file = os.path.join(self.folder_catatan, nama_file)
                # Buat tombol untuk tiap catatan
                row_layout = QHBoxLayout()
                row_widget = QWidget()
                row_widget.setLayout(row_layout)

                btn = QPushButton(nama_catatan)
                btn.setStyleSheet("""
                QPushButton{
                        background-color:rgb(19, 46, 53);
                        border-radius:3px;
                        color :White;
                        font-weight:bold;
                        font-size:13px;
                        padding: 10px;
                        border: 2px solid Gray;

                }
                QPushButton:hover{
                        background-color:#0D1F23;
                        border-color: rgb(76, 255, 228);
                        font-size:18px;
                }
                """)
                row_layout.addWidget(btn)
                btn.clicked.connect(partial(self.BukaCatatan, path_file))
                
                btn_delete = QPushButton("🗑️")
                btn_delete.setFixedSize(40, 40)
                btn_delete.setStyleSheet("""
                QPushButton{
                    background-color:rgb(150, 0, 0);
                    border-radius:3px;
                    color :White;
                    font-weight:bold;
                    font-size:13px;
                    padding: 10px;
                    border: 2px solid Gray;

                }
                QPushButton:hover{
                    background-color:rgb(200, 0, 0);
                    border-color: rgb(76, 255, 228);
                    font-size:18px;
                }
                """)
                row_layout.addWidget(btn_delete)
                btn_delete.clicked.connect(partial(self.HapusFileCatatan,path_file))
                layout.addWidget(row_widget)
        layout.setAlignment(Qt.AlignTop)#untuk meletakkan button diatas

    # button + di klik
    def TambahCatatan(self):
        self.ui.judul_input.clear()
        self.ui.editor.clear()
        self.ui.btn_Simpan_Catatan_dan_edit.setText("Simpan")
        self.ui.btn_Simpan_Catatan_dan_edit.clicked.disconnect()
        self.ui.btn_Simpan_Catatan_dan_edit.clicked.connect(self.onSimpanCatatanBaru)


    def BukaCatatan(self, path):
        with open(path, "r", encoding="utf-8") as file:
            isi = file.read()

        #Yang bagian ini digunakan untuk menampilkan isi file ke text edit-nya
        self.ui.editor.setPlainText(isi)

        nama_file= os.path.splitext(os.path.basename(path))[0]
        self.ui.judul_input.setText(nama_file)

        self.ui.btn_Simpan_Catatan_dan_edit.setText("Edit")
        #Memutuskan event sebelumnya
        self.ui.btn_Simpan_Catatan_dan_edit.clicked.disconnect()

        self.ui.btn_Simpan_Catatan_dan_edit.clicked.connect(partial(self.SimpanPerubahanCatatan,path))

    def SimpanPerubahanCatatan(self, path):
        if not path or not os.path.exists(path):
            QMessageBox.warning(self, "Gagal", "Tidak ada file yang sedang dibuka.")
            return

        isi_baru = self.ui.editor.toPlainText()
        try:
                with open(path, "w", encoding="utf-8") as file:
                    file.write(isi_baru)

                QMessageBox.information(self, "Berhasil", "Perubahan berhasil disimpan.")
        except Exception as e:
                QMessageBox.critical(self, "Gagal", f"Error saat menyimpan: {str(e)}")

    # Menampilkan list button folder untuk Materi
    def loadFolderButtons(self):
        # bersihkan dulu kalau ada button lama
        layout = self.ui.verticalLayout_FolderMateri  # pastikan ini adalah layout yang terpasang di scrollAreaWidget_FolderMateri


        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # ambil semua nama folder unik
        folder_list = self.koleksi.distinct("folder")

        # loop dan tambahkan button
        for folder_name in folder_list:
            btn = QPushButton(folder_name)
            btn.setStyleSheet("""
            QPushButton{
                    background-color:rgb(19, 46, 53);
                    border-radius:3px;
                    color :White;
                    font-weight:bold;
                    font-size:13px;
                    padding: 10px;
                    border: 2px solid Gray;

            }
            QPushButton:hover{
                    background-color:#0D1F23;
                    border-color: rgb(76, 255, 228);
                    font-size:18px;
            }
        """)
            # tangkap folder_name di tiap iterasi
            btn.clicked.connect(partial(self.onFolderClicked, folder_name))
            self.ui.verticalLayout_FolderMateri.addWidget(btn)
    #Menampilkan List Materi
    def onFolderClicked(self, folder_name):
        self.ui.stackedWidget_Materi.setCurrentWidget(self.ui.page_Materi_2)
        # Bersihkan layout sebelum menambahkan halaman baru
        for i in reversed(range(self.ui.verticalLayout_Materi.count())):
            widget = self.ui.verticalLayout_Materi.itemAt(i).widget()
            if widget:
                widget.setParent(None)
        # Buat halaman baru
        page = QWidget()
        page.setStyleSheet("""
        background-color: rgba(0,0,0,0);
        padding:18px;
        border-radius:8px;
        color:white;
        """)
        layout = QVBoxLayout(page)

        # Scroll area agar konten panjang bisa digulir
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidgetResizable(True)
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)

        # Ambil semua data dari MongoDB berdasarkan folder
        hasil = self.koleksi.find({"folder": folder_name}).sort("Time", 1)
        for i, data in enumerate(hasil):
            if i >= 1:
                break
            # Judul
            judul = QLabel(f"{data.get('judul', '-')}")
            judul.setStyleSheet("""
            qproperty-alignment: AlignCenter;
            background-color:#202f2f;
            padding:10px;
            font-size:16px;
            font-weight:bold;
            border-radius:15px;
            """)
            judul.setMaximumHeight(50)
            scroll_layout.addWidget(judul)

            isi = QLabel(f"{data.get('materi', '-')}")
            isi.setStyleSheet("""
            background-color: rgba(0,0,0, 90);
            font-size:16px;
            border-radius:8px;
            color:white;
            """)
            isi.adjustSize()
            # isi.setMinimumWidth(300)
            # isi.setMaximumWidth(600)

            scroll_layout.addWidget(isi)

            # Contoh
            contoh_text = data.get("contoh")
            if contoh_text:
                contoh = QLabel(f"Contoh:\n{contoh_text}")
                contoh.setWordWrap(True)
                contoh.setStyleSheet("""
                background-color:#1a3935;
                padding:18px;
                font-size:15px;
                border-radius:3px;
                """)
                scroll_layout.addWidget(contoh)

            # Peringatan
            peringatan_text = data.get("peringatan")
            if peringatan_text:
                peringatan = QLabel(f"Peringatan:\n{peringatan_text}")
                peringatan.setWordWrap(True)
                peringatan.setStyleSheet("""
                background-color: #6f7e81;
                padding: 18px;
                font-size: 15px;
                border-radius: 15px;
                border: solid 9px white;
                color: black;
                """)
                scroll_layout.addWidget(peringatan)

        # Gabungkan layout scroll ke halaman
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)
        layout.setAlignment(Qt.AlignTop)
        # Tambahkan halaman ke stackedWidget dan tampilkan
        self.ui.verticalLayout_Materi.addWidget(page)
        #Menampilkan nama judul di sidebar kanan
        self.loadJudulButtons(folder_name)

    # Menampilkan list judul
    def loadJudulButtons(self, folder_name):
        # Bersihkan dulu kalau ada button lama
        layout = self.ui.verticalLayout_JudulMateri

        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # Ambil semua dokumen dari folder tertentu
        hasil = self.koleksi.find({"folder": folder_name}).sort("Time",1)

        # Ambil semua judul unik dari hasil tersebut
        judul_set = []
        for data in hasil:
            judul = data.get("judul")
            if judul and judul not in judul_set:
                judul_set.append(judul)


        # Loop dan tambahkan button
        for judul in judul_set:
            btn = QPushButton(judul)
            btn.setStyleSheet("""
            QPushButton{
                background-color:#4e6a62;
                border-radius:3px;
                color :White;
                font-weight:bold;
                font-size:13px;
                padding: 10px;
                border: 2px solid Gray;
            }
            QPushButton:hover{
                background-color:#0D1F23;
                border-color: rgb(76, 255, 228);
                font-size:18px;
            }
            """)
            btn.clicked.connect(partial(self.onJudulClicked, judul))
            layout.addWidget(btn)
            layout.setAlignment(Qt.AlignTop)


    def onJudulClicked(self, judul):
        for i in reversed(range(self.ui.verticalLayout_Materi.count())):
            widget = self.ui.verticalLayout_Materi.itemAt(i).widget()
            if widget:
                widget.setParent(None)
        # Buat halaman baru
        page = QWidget()
        page.setStyleSheet("""
        background-color: rgba(0,0,0,0);
        padding:18px;
        border-radius:8px;
        color:white;
        """)
        layout = QVBoxLayout(page)

        # Scroll area agar konten panjang bisa digulir
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)

        # Ambil semua data dari MongoDB berdasarkan judul
        hasil = self.koleksi.find({"judul": judul}).sort("Time", 1)
        for i, data in enumerate(hasil):
            if i >= 1:
                break

             # Judul
            judul = QLabel(f"{data.get('judul', '-')}")
            judul.setStyleSheet("""
            qproperty-alignment: AlignCenter;
            background-color:#202f2f;
            padding:10px;
            font-size:16px;
            font-weight:bold;
            border-radius:15px;
            """)
            judul.setMaximumHeight(50)
            scroll_layout.addWidget(judul)

            isi = QLabel(f"{data.get('materi', '-')}")
            isi.setStyleSheet("""
            background-color: rgba(0,0,0, 90);
            font-size:16x;
            border-radius:8px;
            color:white;
            """)
            isi.adjustSize()
            scroll_layout.addWidget(isi)

             # Contoh
            contoh_text = data.get("contoh")
            if contoh_text:
                contoh = QLabel(f"Contoh:\n{contoh_text}")
                contoh.setWordWrap(True)
                contoh.setStyleSheet("""
                background-color:#1a3935;
                padding:18px;
                font-size:15px;
                border-radius:3px;
                """)
                scroll_layout.addWidget(contoh)

             # Peringatan
            peringatan_text = data.get("peringatan")
            if peringatan_text:
                peringatan = QLabel(f"Peringatan:\n{peringatan_text}")
                peringatan.setWordWrap(True)
                peringatan.setStyleSheet("""
                background-color: #6f7e81;
                padding: 18px;
                font-size: 15px;
                border-radius: 15px;
                border: solid 9px white;
                color: black;
                """)
                scroll_layout.addWidget(peringatan)

         # Gabungkan layout scroll ke halaman
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)

         # Tambahkan halaman ke stackedWidget dan tampilkan
        self.ui.verticalLayout_Materi.addWidget(page)

  
    #Membuka halaman beranda, materi,dan catatan
    def bukaPage(self, nama_halaman):
        sidebar_pages = {
            "Beranda": self.ui.page_Beranda2,
            "Materi": self.ui.page_Materi_3,
            "Catatan": self.ui.page_Catatan_2,
            "Quis": self.ui.page_Quis_2
        }

        materi_pages = {
            "Beranda": self.ui.page_Beranda,
            "Materi": self.ui.page_Materi_2,
            "Catatan": self.ui.page_Catatan,
            "Quis": self.ui.page_Quis
        }

        # Set halaman yang aktif
        self.ui.stackedWidget_Sidebar.setCurrentWidget(sidebar_pages.get(nama_halaman))
        self.ui.stackedWidget_Materi.setCurrentWidget(materi_pages.get(nama_halaman))

        # Hanya sembunyikan sidebar saat di Beranda
        if nama_halaman == "Beranda":
            self.ui.stackedWidget_Sidebar.hide()
        else:
            self.ui.stackedWidget_Sidebar.show()

        # Tambahan khusus untuk Materi
        if nama_halaman == "Materi":
            self.loadFolderButtons()
        if nama_halaman == "Quis":
            self.loadListQuis()

    #USER_LOGIN
    def loginUser(self):
        self.username = self.ui.lineEdit_LoginUsername.text()
        password = self.ui.lineEdit_LoginPassword.text()

        if not self.username or not password:
            QMessageBox.warning(self, "Input Kosong", "Username dan Password harus diisi.")
            return

        try:
            cursor = self.conn.cursor()
            query = "SELECT * FROM student WHERE username = %s AND password = %s"
            cursor.execute(query, (self.username, password))
            result = cursor.fetchone()
            cursor.close()

            if result:
                self.loadFolderButtons()
                self.ui.stackedWidget_Sidebar.hide()
                self.ui.stackedWidget_Utama.setCurrentWidget(self.ui.Page_Main)
                self.ui.stackedWidget_Materi.setCurrentWidget(self.ui.page_Beranda)
            else:
                QMessageBox.critical(self, "Login Gagal", "Username atau password salah.")

        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Error", f"Gagal mengakses database:\n{err}")

    #REGISTER
    def simpanData(self):
        fields = {
            "nama": self.ui.lineEdit_NamaLengkap,
            "email": self.ui.lineEdit_Email,
            "username": self.ui.lineEdit_Username,
            "password": self.ui.lineEdit_Password
        }

        for label, field in fields.items():
            if not field.text().strip():
                QMessageBox.warning(self, "Input Kosong", f"{label} belum diisi.")
                return


            # Ambil nilai dari QLineEdit
        nama = self.ui.lineEdit_NamaLengkap.text()
        email = self.ui.lineEdit_Email.text()
        username = self.ui.lineEdit_Username.text()
        password = self.ui.lineEdit_Password.text()

        try:
            cursor = self.conn.cursor()
            query = "INSERT INTO student (nama, email, username, password) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (nama, email, username, password,))
            self.conn.commit()
            cursor.close()

            self.ui.stackedWidget_Utama.setCurrentWidget(self.ui.Page_Main)
            self.ui.stackedWidget_Materi.setCurrentWidget(self.ui.page_Beranda)

            for field in fields.values():
                field.clear()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Gagal", f"Gagal menyimpan data:\n{err}")

    #KEMBALI KEHALAMAN LOGIN
    def kembaliPageLogin(self):
        self.ui.stackedWidget_Utama.setCurrentWidget(self.ui.Page_Login)
    #PINDAH KE HALAMAN MAIN
    def bukaPageDaftar(self):
        self.ui.stackedWidget_Utama.setCurrentWidget(self.ui.Page_Daftar)


# Quis 

    def loadListQuis(self):
        layout = self.ui.verticalLayout_SideBar_Quis

        # Bersihkan layout
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        if self.koleksi_Soal is None:
            QMessageBox.warning(self, "Koneksi Gagal", "Tidak dapat mengambil data soal dari database.")
            return

        soal_list = self.koleksi_Soal.distinct("Kategori")

        for kategori_name in soal_list:
            row_layout = QHBoxLayout()
            row_widget = QWidget()
            row_widget.setLayout(row_layout)

            btn_soal = QPushButton(kategori_name)
            btn_soal.setStyleSheet("""                
                QPushButton{
                    background-color:rgb(19, 46, 53);
                    border-radius:3px;
                    color :White;
                    font-weight:bold;
                    font-size:13px;
                    padding: 10px;
                    border: 2px solid Gray;
                }
                QPushButton:hover{
                    background-color:#0D1F23;
                    border-color: rgb(76, 255, 228);
                    font-size:18px;
                }""")  # stylesheet tetap
            btn_soal.clicked.connect(partial(self.loadSoalButtons, kategori_name))

            row_layout.addWidget(btn_soal)
            layout.addWidget(row_widget)
            layout.setAlignment(Qt.AlignTop)

    def onListSoalClicked(self, soal_name):
        self.ui.stackedWidget_Materi.setCurrentWidget(self.ui.page_Quis)
    
        layout = self.ui.verticalLayout_Soal
        # method refresh yang yang menghapus sampai kebagian layoutnya
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
            else:
                child_layout = item.layout()
                if child_layout:
                    while child_layout.count():
                        sub_item = child_layout.takeAt(0)
                        sub_widget = sub_item.widget()
                        if sub_widget:
                            sub_widget.deleteLater()
                    child_layout.deleteLater()
        hasil = self.koleksi_Soal.find_one({"Nama_Soal": soal_name})
        if not hasil:
            QMessageBox.warning(self, "Tidak Ditemukan", f"Soal '{soal_name}' tidak ditemukan.")
            return
        self.soal = hasil["Nama_Soal"]
        soal_dict = hasil.get("soal", {})
        self.radio_group_list = []  # Simpan semua grup radio untuk evaluasi nanti
        
        no = 1

        for key in sorted(soal_dict.keys()):
            data = soal_dict[key]
            pertanyaan = data["pertanyaan"]
            jawaban_dict = data["jawaban"]
    
            # Label pertanyaan
            label = QLabel(f"{no}. {pertanyaan}")
            label.setWordWrap(True)
            label.setMaximumSize(16777215, 40)
            label.setStyleSheet("""
            background-color:#202f2f;
            padding:10px;
            font-size:16px;
            font-weight:bold;
            border-radius:4px;
            """)
            layout.addWidget(label)
    
            # Group radio button
            group = QButtonGroup(self)
            opsi_layout = QVBoxLayout()
    
            for opsi in ["A", "B", "C", "D"]:
                radio = QRadioButton(f"{opsi}. {jawaban_dict[opsi]}")
                radio.setStyleSheet("""
                QRadioButton {
                    font-size: 14px;
                    color: white;
                    padding: 5px;
                }
                QRadioButton::indicator {
                    width: 18px;
                    height: 18px;
                    border-radius: 10px;
                    border: 2px solid #999;
                
                }
                QRadioButton::indicator:checked {
                    background-color:rgb(76, 255, 228) ;
                    border: 2px solid #2e8b57;
                }
                QRadioButton::indicator:hover {
                    border: 2px solid #76eec6;
                    background-color:rgb(76, 255, 25) ;
                }
                """)
                group.addButton(radio)
                group.setId(radio, ord(opsi))  # Simpan ID berdasarkan huruf
                opsi_layout.addWidget(radio)
    
            layout.addLayout(opsi_layout)
            self.radio_group_list.append((key, group))  # Simpan dengan key soal

            no += 1 
        btn_simpan = QPushButton("Simpan Jawaban")
        btn_simpan.setFixedHeight(40)
        btn_simpan.setStyleSheet("""
        QPushButton{
            background-color:rgb(19, 46, 53);
            border-radius:6px;
            color :white;
            padding:2px;
            font-weight:bold;
            font-size:17px;
        }
        QPushButton:hover{
            background-color:#0D1F23;
        }
        """)
        btn_simpan.clicked.connect(self.cekJawaban)  # Ganti dengan nama fungsi kamu
        layout.addStretch()
        layout.addWidget(btn_simpan)
    # method ini belum di pelajari
    def cekJawaban(self):
        total_soal = len(self.radio_group_list)
        benar = 0
        jawaban_user = {}
        hasil_per_soal = [] 
        self.waktu_menjawab = datetime.now()

        for key, group in self.radio_group_list:
            selected_id = group.checkedId()
            huruf = chr(selected_id) if selected_id != -1 else "-"
            jawaban_user[key] = huruf   

            dokumen = self.koleksi_Soal.find_one({f"soal.{key}": {"$exists": True}})
            if dokumen:
                jawaban_benar = dokumen["soal"][key]["jawaban_benar"]
                if huruf == jawaban_benar:
                    benar += 1
                    hasil_per_soal.append(
                        f"<li>{key}: <span style='color:green;'>✔️ {huruf}</span></li>"
                    )
                else:
                    hasil_per_soal.append(
                        f"<li>{key}: <span style='color:red;'>❌ {huruf}</span> "
                        f"(Benar: <b>{jawaban_benar}</b>)</li>"
                    )
            else:
                hasil_per_soal.append(
                    f"<li>{key}: <span style='color:gray;'>❓ Tidak ditemukan di database</span></li>"
                )   

        skor = round((benar / total_soal) * 100)    
        self.nilai_soal = skor
        self.kirimDataKeServer()
        hasil_html = f"""
        <div style="font-family:'Segoe UI'; font-size:14px;">
            <h3 style="color:#2196F3;">Skor Kamu: {skor}/100</h3>
            <p><b>✔️ Benar:</b> {benar} dari {total_soal}</p>
            <p><b> Rangkuman Jawaban:</b></p>
            <ul style="list-style-type: none; padding-right:15px;">
                {''.join(hasil_per_soal)}
            </ul>
        </div>
        """ 

        msg = QMessageBox(self)
        msg.setWindowTitle("Hasil Penilaian")
        msg.setIcon(QMessageBox.Information)
        msg.setTextFormat(Qt.RichText)
        msg.setText(hasil_html)
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec_()
    # untuk mengirim data nilai 
    def kirimDataKeServer(self):
        try:
            cursor = self.conn.cursor()
            # utk mengecek duplikat nama dan soal 
            cek_query = """
                SELECT COUNT(*) FROM nilai_soal_user
                WHERE username = %s AND soal = %s
            """
            cursor.execute(cek_query, (self.username, self.soal))
            jumlah = cursor.fetchone()[0]

            if jumlah > 0:
                QMessageBox.warning(self, "Peringatan", "data soal ini tidak bisa diisi lagi keculai diizinkan admin ada.")
                cursor.close()
                return

            # Query insert ke tabel hasil_soal
            query = """
                INSERT INTO nilai_soal_user (username, soal, waktu, nilai)
                VALUES (%s, %s, %s, %s)
            """

            # Ambil data dari variabel global class
            values = (
                self.username,
                self.soal,
                self.waktu_menjawab,
                self.nilai_soal
            )

            cursor.execute(query, values)
            self.conn.commit()
            cursor.close()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Error", f"Gagal mengirim data ke server:\n{err}")

    # meload nama_soal
    def loadSoalButtons(self,kategori):
        self.ui.stackedWidget_Materi.setCurrentWidget(self.ui.page_Quis)
        layout = self.ui.verticalLayout_namaSoal

        # Bersihkan dulu kalau ada button lama
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # Ambil semua dokumen dari folder tertentu
        hasil = self.koleksi_Soal.find({"Kategori": kategori})
        # Ambil semua judul unik dari hasil tersebut
        judul_set = []
        # mengambil dari dari variabel hasil 
        for data in hasil:
            kategoris = data.get("Kategori")
            soal = data.get("Nama_Soal")
            # validasi data untuk memfilter data
            if soal and soal not in judul_set:
                judul_set.append(soal)


        # Loop dan tambahkan button
        for soal in judul_set:

            row_layout = QHBoxLayout()
            row_widget = QWidget()
            row_widget.setLayout(row_layout)

            # Tombol kategori
            btn_judul = QPushButton(soal)
            btn_judul.setStyleSheet("""
            QPushButton{
                background-color:#4e6a62;
                border-radius:3px;
                color :White;
                font-weight:bold;
                font-size:13px;
                padding: 10px;
                border: 2px solid Gray;
            }
            QPushButton:hover{
                background-color:#0D1F23;
                border-color: rgb(76, 255, 228);
                font-size:18px;
            }
            """)

            btn_judul.clicked.connect(partial(self.onListSoalClicked, soal))
            
            # Tambahkan ke layout baris
            row_layout.addWidget(btn_judul)

            layout.addWidget(row_widget)
            layout.setAlignment(Qt.AlignTop)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = MainWindow()
    widget.show()
    sys.exit(app.exec())

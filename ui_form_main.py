# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QLayout, QLineEdit, QMainWindow, QMenuBar,
    QPushButton, QScrollArea, QSizePolicy, QSpacerItem,
    QStackedWidget, QStatusBar, QTextEdit, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1920, 1080)
        MainWindow.setStyleSheet(u"QMainWindow{\n"
"Background-color:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(0, 0, 0, 255),stop: 0.5 rgb(19, 46, 53), stop:1 rgba(0, 0, 0, 255))\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_6 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(2, 2, 2, 0)
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")

        self.horizontalLayout_6.addLayout(self.horizontalLayout_3)

        self.stackedWidget_Utama = QStackedWidget(self.centralwidget)
        self.stackedWidget_Utama.setObjectName(u"stackedWidget_Utama")
        self.Page_Main = QWidget()
        self.Page_Main.setObjectName(u"Page_Main")
        self.horizontalLayout_2 = QHBoxLayout(self.Page_Main)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setSpacing(7)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setSizeConstraint(QLayout.SizeConstraint.SetMaximumSize)
        self.horizontalLayout_7.setContentsMargins(8, 0, -1, -1)
        self.widget = QWidget(self.Page_Main)
        self.widget.setObjectName(u"widget")
        self.widget.setMaximumSize(QSize(450, 16777215))
        self.widget.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
"}")
        self.horizontalLayout_8 = QHBoxLayout(self.widget)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 11, -1, 11)
        self.SideBarSmall = QWidget(self.widget)
        self.SideBarSmall.setObjectName(u"SideBarSmall")
        self.SideBarSmall.setStyleSheet(u"QWidget{\n"
"background-color:rgb(19, 46, 53);\n"
"border-radius:12px;\n"
"}")
        self.verticalLayout_10 = QVBoxLayout(self.SideBarSmall)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(11, -1, -1, -1)
        self.btnBeranda1 = QPushButton(self.SideBarSmall)
        self.btnBeranda1.setObjectName(u"btnBeranda1")
        self.btnBeranda1.setMaximumSize(QSize(16777215, 60))
        self.btnBeranda1.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"	background-color:#0D171A;\n"
"    border-radius: 8px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	font-family: \"Century Gothic\";\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(197, 197, 197);\n"
"	color:rgb(33, 57, 37);\n"
"}\n"
"\n"
"\n"
"")
        self.btnBeranda1.setIconSize(QSize(30, 30))

        self.verticalLayout_10.addWidget(self.btnBeranda1)

        self.verticalSpacer_11 = QSpacerItem(20, 37, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_10.addItem(self.verticalSpacer_11)

        self.btnMateri1 = QPushButton(self.SideBarSmall)
        self.btnMateri1.setObjectName(u"btnMateri1")
        self.btnMateri1.setMaximumSize(QSize(16777215, 60))
        self.btnMateri1.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"	background-color:#0D171A;\n"
"    border-radius: 8px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	font-family: \"Century Gothic\";\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(197, 197, 197);\n"
"	color:rgb(33, 57, 37);\n"
"}\n"
"\n"
"\n"
"")
        self.btnMateri1.setIconSize(QSize(30, 30))

        self.verticalLayout_10.addWidget(self.btnMateri1)

        self.verticalSpacer = QSpacerItem(20, 37, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_10.addItem(self.verticalSpacer)

        self.btnCatatan1 = QPushButton(self.SideBarSmall)
        self.btnCatatan1.setObjectName(u"btnCatatan1")
        self.btnCatatan1.setMaximumSize(QSize(16777215, 60))
        self.btnCatatan1.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"	background-color:#0D171A;\n"
"    border-radius: 8px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	font-family: \"Century Gothic\";\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(197, 197, 197);\n"
"	color:rgb(33, 57, 37);\n"
"}\n"
"\n"
"\n"
"")
        self.btnCatatan1.setIconSize(QSize(30, 30))

        self.verticalLayout_10.addWidget(self.btnCatatan1)

        self.verticalSpacer_14 = QSpacerItem(20, 37, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_10.addItem(self.verticalSpacer_14)

        self.btnQuis = QPushButton(self.SideBarSmall)
        self.btnQuis.setObjectName(u"btnQuis")
        self.btnQuis.setMaximumSize(QSize(16777215, 60))
        self.btnQuis.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"	background-color:#0D171A;\n"
"    border-radius: 8px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	font-family: \"Century Gothic\";\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(197, 197, 197);\n"
"	color:rgb(33, 57, 37);\n"
"}\n"
"\n"
"\n"
"")
        self.btnQuis.setIconSize(QSize(30, 30))

        self.verticalLayout_10.addWidget(self.btnQuis)

        self.verticalSpacer_2 = QSpacerItem(20, 500, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_10.addItem(self.verticalSpacer_2)

        self.btn_Logout1 = QPushButton(self.SideBarSmall)
        self.btn_Logout1.setObjectName(u"btn_Logout1")
        self.btn_Logout1.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"	background-color:#0D171A;\n"
"    border-radius: 8px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	font-family: \"Century Gothic\";\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(197, 197, 197);\n"
"	color:rgb(33, 57, 37);\n"
"}\n"
"\n"
"\n"
"")
        self.btn_Logout1.setIconSize(QSize(30, 30))

        self.verticalLayout_10.addWidget(self.btn_Logout1)


        self.horizontalLayout_8.addWidget(self.SideBarSmall)

        self.stackedWidget_Sidebar = QStackedWidget(self.widget)
        self.stackedWidget_Sidebar.setObjectName(u"stackedWidget_Sidebar")
        self.stackedWidget_Sidebar.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
"}")
        self.page_Materi_3 = QWidget()
        self.page_Materi_3.setObjectName(u"page_Materi_3")
        self.verticalLayout_5 = QVBoxLayout(self.page_Materi_3)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.pushButton_3 = QPushButton(self.page_Materi_3)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setMaximumSize(QSize(16777215, 16777215))
        self.pushButton_3.setStyleSheet(u"QPushButton {\n"
"	background-color: rgba(0,0,0,0);\n"
"	color:white;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:30px;\n"
"	padding:10px;\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.pushButton_3.setIconSize(QSize(30, 30))

        self.verticalLayout_5.addWidget(self.pushButton_3)

        self.scrollArea_FolderMateri = QScrollArea(self.page_Materi_3)
        self.scrollArea_FolderMateri.setObjectName(u"scrollArea_FolderMateri")
        self.scrollArea_FolderMateri.setMaximumSize(QSize(350, 16777215))
        self.scrollArea_FolderMateri.setStyleSheet(u"QScrollArea{\n"
"background-color: rgba(0,0,0,0);\n"
"}")
        self.scrollArea_FolderMateri.setWidgetResizable(True)
        self.scrollAreaWidget_FolderMateri = QWidget()
        self.scrollAreaWidget_FolderMateri.setObjectName(u"scrollAreaWidget_FolderMateri")
        self.scrollAreaWidget_FolderMateri.setGeometry(QRect(0, 0, 61, 16))
        self.verticalLayout_6 = QVBoxLayout(self.scrollAreaWidget_FolderMateri)
        self.verticalLayout_6.setSpacing(1)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setSizeConstraint(QLayout.SizeConstraint.SetMaximumSize)
        self.verticalLayout_6.setContentsMargins(-1, 0, -1, -1)
        self.verticalLayout_FolderMateri = QVBoxLayout()
        self.verticalLayout_FolderMateri.setObjectName(u"verticalLayout_FolderMateri")

        self.verticalLayout_6.addLayout(self.verticalLayout_FolderMateri)

        self.scrollArea_FolderMateri.setWidget(self.scrollAreaWidget_FolderMateri)

        self.verticalLayout_5.addWidget(self.scrollArea_FolderMateri)

        self.stackedWidget_Sidebar.addWidget(self.page_Materi_3)
        self.page_Catatan_2 = QWidget()
        self.page_Catatan_2.setObjectName(u"page_Catatan_2")
        self.verticalLayout_19 = QVBoxLayout(self.page_Catatan_2)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.btn_Catatan2_2 = QPushButton(self.page_Catatan_2)
        self.btn_Catatan2_2.setObjectName(u"btn_Catatan2_2")
        self.btn_Catatan2_2.setMaximumSize(QSize(10000, 60))
        self.btn_Catatan2_2.setStyleSheet(u"QPushButton {\n"
"	background-color: rgba(0,0,0,0);\n"
"	color:white;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:30px;\n"
"	padding:10px;\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.btn_Catatan2_2.setIconSize(QSize(30, 30))

        self.verticalLayout_19.addWidget(self.btn_Catatan2_2)

        self.btnTambahCatatan = QPushButton(self.page_Catatan_2)
        self.btnTambahCatatan.setObjectName(u"btnTambahCatatan")
        self.btnTambahCatatan.setStyleSheet(u"QPushButton{\n"
"	background-color:#2D4A53;\n"
"	border-radius:15px;\n"
"	color :#AFB3B7;\n"
"	padding:15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"}\n"
"QPushButton:hover{\n"
"	background-color:#0D1F23;\n"
"}")

        self.verticalLayout_19.addWidget(self.btnTambahCatatan)

        self.scrollArea_Catatan = QScrollArea(self.page_Catatan_2)
        self.scrollArea_Catatan.setObjectName(u"scrollArea_Catatan")
        self.scrollArea_Catatan.setMaximumSize(QSize(350, 16777215))
        self.scrollArea_Catatan.setStyleSheet(u"QScrollArea{\n"
"background-color: rgba(0,0,0,0);\n"
"}")
        self.scrollArea_Catatan.setWidgetResizable(True)
        self.scrollAreaWidget_Catatan = QWidget()
        self.scrollAreaWidget_Catatan.setObjectName(u"scrollAreaWidget_Catatan")
        self.scrollAreaWidget_Catatan.setGeometry(QRect(0, 0, 286, 829))
        self.verticalLayout_24 = QVBoxLayout(self.scrollAreaWidget_Catatan)
        self.verticalLayout_24.setSpacing(1)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_24.setSizeConstraint(QLayout.SizeConstraint.SetMaximumSize)
        self.verticalLayout_24.setContentsMargins(-1, 0, -1, -1)
        self.verticalLayout_Catatan = QVBoxLayout()
        self.verticalLayout_Catatan.setObjectName(u"verticalLayout_Catatan")

        self.verticalLayout_24.addLayout(self.verticalLayout_Catatan)

        self.scrollArea_Catatan.setWidget(self.scrollAreaWidget_Catatan)

        self.verticalLayout_19.addWidget(self.scrollArea_Catatan)

        self.stackedWidget_Sidebar.addWidget(self.page_Catatan_2)
        self.page_Beranda2 = QWidget()
        self.page_Beranda2.setObjectName(u"page_Beranda2")
        self.verticalLayout_22 = QVBoxLayout(self.page_Beranda2)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.btnBeranda2_3 = QPushButton(self.page_Beranda2)
        self.btnBeranda2_3.setObjectName(u"btnBeranda2_3")
        self.btnBeranda2_3.setMaximumSize(QSize(16777215, 60))
        self.btnBeranda2_3.setStyleSheet(u"QPushButton {\n"
"	background-color: rgba(0,0,0,0);\n"
"	color:white;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:30px;\n"
"	padding:10px;\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.btnBeranda2_3.setIconSize(QSize(30, 30))

        self.verticalLayout_22.addWidget(self.btnBeranda2_3)

        self.verticalLayout_21 = QVBoxLayout()
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")

        self.verticalLayout_22.addLayout(self.verticalLayout_21)

        self.stackedWidget_Sidebar.addWidget(self.page_Beranda2)
        self.page_Quis_2 = QWidget()
        self.page_Quis_2.setObjectName(u"page_Quis_2")
        self.verticalLayout_20 = QVBoxLayout(self.page_Quis_2)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.scrollArea = QScrollArea(self.page_Quis_2)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 105, 91))
        self.verticalLayout_26 = QVBoxLayout(self.scrollAreaWidgetContents_3)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.LabelQuis = QPushButton(self.scrollAreaWidgetContents_3)
        self.LabelQuis.setObjectName(u"LabelQuis")
        self.LabelQuis.setMaximumSize(QSize(16777215, 60))
        self.LabelQuis.setStyleSheet(u"QPushButton {\n"
"	background-color: rgba(0,0,0,0);\n"
"	color:white;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:30px;\n"
"	padding:10px;\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.LabelQuis.setIconSize(QSize(30, 30))

        self.verticalLayout_26.addWidget(self.LabelQuis)

        self.verticalLayout_SideBar_Quis = QVBoxLayout()
        self.verticalLayout_SideBar_Quis.setObjectName(u"verticalLayout_SideBar_Quis")

        self.verticalLayout_26.addLayout(self.verticalLayout_SideBar_Quis)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents_3)

        self.verticalLayout_20.addWidget(self.scrollArea)

        self.stackedWidget_Sidebar.addWidget(self.page_Quis_2)

        self.horizontalLayout_8.addWidget(self.stackedWidget_Sidebar)


        self.horizontalLayout_7.addWidget(self.widget)


        self.horizontalLayout_2.addLayout(self.horizontalLayout_7)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(-1, -1, 6, -1)
        self.stackedWidget_Materi = QStackedWidget(self.Page_Main)
        self.stackedWidget_Materi.setObjectName(u"stackedWidget_Materi")
        self.page_Materi_2 = QWidget()
        self.page_Materi_2.setObjectName(u"page_Materi_2")
        self.page_Materi_2.setStyleSheet(u"QWidget{\n"
"    background: qlineargradient(\n"
"        x2:0, y1:1,\n"
"        x2:1, y2:1,\n"
"        stop:0 #040e0f,\n"
"        stop:1 #054247\n"
"    );\n"
"    font-family: \"Century Gothic\";\n"
"    font-size: 15px;\n"
"    color: #E9FFFF;\n"
"\n"
"    border-radius: 10px;\n"
"\n"
"}")
        self.horizontalLayout_10 = QHBoxLayout(self.page_Materi_2)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.verticalLayout_Materi = QVBoxLayout()
        self.verticalLayout_Materi.setObjectName(u"verticalLayout_Materi")
        self.widget_2 = QWidget(self.page_Materi_2)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setMinimumSize(QSize(467, 0))

        self.verticalLayout_Materi.addWidget(self.widget_2)


        self.horizontalLayout_10.addLayout(self.verticalLayout_Materi)

        self.LayoutMateri = QVBoxLayout()
        self.LayoutMateri.setObjectName(u"LayoutMateri")
        self.widgetSubBabMateri = QWidget(self.page_Materi_2)
        self.widgetSubBabMateri.setObjectName(u"widgetSubBabMateri")
        self.widgetSubBabMateri.setMaximumSize(QSize(300, 16777215))
        self.widgetSubBabMateri.setStyleSheet(u"QWidget{\n"
"background-color:#0D171A;\n"
"border-radius:12px;\n"
"}")
        self.verticalLayout = QVBoxLayout(self.widgetSubBabMateri)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.scrollArea_JudulMateri = QScrollArea(self.widgetSubBabMateri)
        self.scrollArea_JudulMateri.setObjectName(u"scrollArea_JudulMateri")
        self.scrollArea_JudulMateri.setWidgetResizable(True)
        self.scrollArea_JudulMateri.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 278, 958))
        self.verticalLayout_3 = QVBoxLayout(self.scrollAreaWidgetContents_2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_JudulMateri = QVBoxLayout()
        self.verticalLayout_JudulMateri.setObjectName(u"verticalLayout_JudulMateri")

        self.verticalLayout_3.addLayout(self.verticalLayout_JudulMateri)

        self.scrollArea_JudulMateri.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout.addWidget(self.scrollArea_JudulMateri)


        self.LayoutMateri.addWidget(self.widgetSubBabMateri)


        self.horizontalLayout_10.addLayout(self.LayoutMateri)

        self.stackedWidget_Materi.addWidget(self.page_Materi_2)
        self.page_Quis = QWidget()
        self.page_Quis.setObjectName(u"page_Quis")
        self.page_Quis.setStyleSheet(u"QWidget{\n"
"    background: qlineargradient(\n"
"        x2:0, y1:1,\n"
"        x2:1, y2:1,\n"
"        stop:0 #040e0f,\n"
"        stop:1 #054247\n"
"    );\n"
"    font-family: \"Century Gothic\";\n"
"    font-size: 15px;\n"
"    color: #E9FFFF;\n"
"\n"
"    border-radius: 10px;\n"
"\n"
"}")
        self.horizontalLayout = QHBoxLayout(self.page_Quis)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout_Quis = QVBoxLayout()
        self.verticalLayout_Quis.setObjectName(u"verticalLayout_Quis")
        self.widget_9 = QWidget(self.page_Quis)
        self.widget_9.setObjectName(u"widget_9")
        self.widget_9.setMinimumSize(QSize(467, 0))
        self.verticalLayout_8 = QVBoxLayout(self.widget_9)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_Soal = QVBoxLayout()
        self.verticalLayout_Soal.setObjectName(u"verticalLayout_Soal")

        self.verticalLayout_8.addLayout(self.verticalLayout_Soal)


        self.verticalLayout_Quis.addWidget(self.widget_9)


        self.horizontalLayout.addLayout(self.verticalLayout_Quis)

        self.LayoutQuis = QVBoxLayout()
        self.LayoutQuis.setObjectName(u"LayoutQuis")
        self.widgetNamaSoal = QWidget(self.page_Quis)
        self.widgetNamaSoal.setObjectName(u"widgetNamaSoal")
        self.widgetNamaSoal.setMaximumSize(QSize(300, 16777215))
        self.widgetNamaSoal.setStyleSheet(u"QWidget{\n"
"background-color:#0D171A;\n"
"border-radius:12px;\n"
"}")
        self.verticalLayout_28 = QVBoxLayout(self.widgetNamaSoal)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.scrollArea_namaSoal = QScrollArea(self.widgetNamaSoal)
        self.scrollArea_namaSoal.setObjectName(u"scrollArea_namaSoal")
        self.scrollArea_namaSoal.setWidgetResizable(True)
        self.scrollArea_namaSoal.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.scrollAreaWidgetContents_6 = QWidget()
        self.scrollAreaWidgetContents_6.setObjectName(u"scrollAreaWidgetContents_6")
        self.scrollAreaWidgetContents_6.setGeometry(QRect(0, 0, 278, 958))
        self.verticalLayout_29 = QVBoxLayout(self.scrollAreaWidgetContents_6)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_namaSoal = QVBoxLayout()
        self.verticalLayout_namaSoal.setObjectName(u"verticalLayout_namaSoal")

        self.verticalLayout_29.addLayout(self.verticalLayout_namaSoal)

        self.scrollArea_namaSoal.setWidget(self.scrollAreaWidgetContents_6)

        self.verticalLayout_28.addWidget(self.scrollArea_namaSoal)


        self.LayoutQuis.addWidget(self.widgetNamaSoal)


        self.horizontalLayout.addLayout(self.LayoutQuis)

        self.stackedWidget_Materi.addWidget(self.page_Quis)
        self.page_Catatan = QWidget()
        self.page_Catatan.setObjectName(u"page_Catatan")
        self.page_Catatan.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
"}")
        self.verticalLayout_2 = QVBoxLayout(self.page_Catatan)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.widget_7 = QWidget(self.page_Catatan)
        self.widget_7.setObjectName(u"widget_7")
        self.widget_7.setMinimumSize(QSize(467, 0))
        self.widget_7.setStyleSheet(u"QWidget{\n"
"}")
        self.verticalLayout_12 = QVBoxLayout(self.widget_7)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.judul_input = QLineEdit(self.widget_7)
        self.judul_input.setObjectName(u"judul_input")
        self.judul_input.setStyleSheet(u"QLineEdit{\n"
"   background-color:#202f2f;\n"
"   padding:10px;\n"
"   font-size:20px;\n"
"	font-family: \"Century Gothic\";\n"
"   font-weight:bold;\n"
"   border-radius:3px;\n"
"   color:white;\n"
"}")

        self.verticalLayout_12.addWidget(self.judul_input)

        self.editor = QTextEdit(self.widget_7)
        self.editor.setObjectName(u"editor")
        self.editor.setStyleSheet(u"QTextEdit {\n"
"    background: qlineargradient(\n"
"        x2:0, y1:1,\n"
"        x2:1, y2:1,\n"
"        stop:0 #040e0f,\n"
"        stop:1 #054247\n"
"    );\n"
"    padding: 22px;\n"
"    font-family: \"Century Gothic\";\n"
"    font-size: 15px;\n"
"    color: #E9FFFF;\n"
"\n"
"    border-radius: 10px;\n"
"    border: 1px solid rgba(0,200,200,0.25);\n"
"\n"
"    selection-background-color: rgba(0,255,200,0.3);\n"
"    selection-color: black;\n"
"}\n"
"")

        self.verticalLayout_12.addWidget(self.editor)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.btn_Simpan_Catatan_dan_edit = QPushButton(self.widget_7)
        self.btn_Simpan_Catatan_dan_edit.setObjectName(u"btn_Simpan_Catatan_dan_edit")
        self.btn_Simpan_Catatan_dan_edit.setStyleSheet(u"            QPushButton{\n"
"                    background-color:rgb(19, 46, 53);\n"
"                    border-radius:3px;\n"
"                    color :White;\n"
"                    font-weight:bold;\n"
"                    font-size:13px;\n"
"                    padding: 10px;\n"
"                    border: 2px solid Gray;\n"
"\n"
"            }\n"
"            QPushButton:hover{\n"
"                    background-color:#0D1F23;\n"
"                    border-color: rgb(76, 255, 228);\n"
"                    font-size:18px;\n"
"            }")

        self.horizontalLayout_19.addWidget(self.btn_Simpan_Catatan_dan_edit)


        self.verticalLayout_12.addLayout(self.horizontalLayout_19)


        self.verticalLayout_2.addWidget(self.widget_7)

        self.stackedWidget_Materi.addWidget(self.page_Catatan)
        self.page_Beranda = QWidget()
        self.page_Beranda.setObjectName(u"page_Beranda")
        self.page_Beranda.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
"}")
        self.horizontalLayout_4 = QHBoxLayout(self.page_Beranda)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.widget_3 = QWidget(self.page_Beranda)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setMaximumSize(QSize(1022, 501))
        self.widget_3.setStyleSheet(u"QWidget{\n"
"	background-color: rgba(0,0,0, 90);\n"
"\n"
"}")
        self.verticalLayout_7 = QVBoxLayout(self.widget_3)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_15 = QLabel(self.widget_3)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setMaximumSize(QSize(1400, 800))
        self.label_15.setStyleSheet(u"QLabel {\n"
"    qproperty-alignment: AlignCenter;\n"
"\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0,\n"
"        x2:1, y2:1,\n"
"        stop:0 #040e0f,\n"
"        stop:1 #054247\n"
"    );\n"
"\n"
"    border-radius: 18px;\n"
"    border: 2px solid rgba(0,255,230,150);  /* neon border */\n"
"\n"
"    font-family: \"Century Gothic\";\n"
"    font-size: 52px;\n"
"    font-weight: 700;\n"
"    letter-spacing: 3px;\n"
"    color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(0, 0, 0, 255), stop:1 rgb(179, 247, 255));\n"
"\n"
"    padding: 25px;\n"
"\n"
"    /* Cyber Glow */\n"
"    text-shadow: 0 0 10px rgba(0,255,255,0.8),\n"
"                 0 0 25px rgba(0,180,255,0.6),\n"
"                 0 0 40px rgba(0,150,255,0.4);\n"
"}\n"
"")
        self.label_15.setWordWrap(True)

        self.verticalLayout_7.addWidget(self.label_15)


        self.horizontalLayout_4.addWidget(self.widget_3)

        self.stackedWidget_Materi.addWidget(self.page_Beranda)

        self.verticalLayout_4.addWidget(self.stackedWidget_Materi)


        self.horizontalLayout_2.addLayout(self.verticalLayout_4)

        self.stackedWidget_Utama.addWidget(self.Page_Main)
        self.page_Admin = QWidget()
        self.page_Admin.setObjectName(u"page_Admin")
        self.horizontalLayout_18 = QHBoxLayout(self.page_Admin)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.stackedWidget_Utama.addWidget(self.page_Admin)
        self.Page_Daftar = QWidget()
        self.Page_Daftar.setObjectName(u"Page_Daftar")
        self.gridLayout_4 = QGridLayout(self.Page_Daftar)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.widget_Daftar = QWidget(self.Page_Daftar)
        self.widget_Daftar.setObjectName(u"widget_Daftar")
        self.widget_Daftar.setMaximumSize(QSize(450, 752))
        self.widget_Daftar.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:15px;\n"
"}")
        self.gridLayout_3 = QGridLayout(self.widget_Daftar)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.btnKembali = QPushButton(self.widget_Daftar)
        self.btnKembali.setObjectName(u"btnKembali")
        self.btnKembali.setStyleSheet(u"QPushButton{\n"
"    qproperty-alignment: AlignCenter;\n"
"    background-color:#11212D;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	padding:10px;\n"
"}\n"
"QPushButton:hover{\n"
"  background-color:#4A5C6A;\n"
"}")

        self.gridLayout_3.addWidget(self.btnKembali, 16, 1, 1, 1)

        self.lineEdit_Password = QLineEdit(self.widget_Daftar)
        self.lineEdit_Password.setObjectName(u"lineEdit_Password")
        self.lineEdit_Password.setStyleSheet(u"QLineEdit{\n"
"	 qproperty-alignment: AlignCenter;\n"
"	background-color:#06141D;\n"
"    font-size: 25px;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	Padding:10px;\n"
"}\n"
"QLineEdit:focus{\n"
"    border: 2px solid rgb(25, 201, 255); \n"
"    background-color: #253745;\n"
"}")
        self.lineEdit_Password.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout_3.addWidget(self.lineEdit_Password, 10, 1, 1, 1)

        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout_3.addItem(self.verticalSpacer_7, 13, 1, 1, 1)

        self.btnRegister = QPushButton(self.widget_Daftar)
        self.btnRegister.setObjectName(u"btnRegister")
        self.btnRegister.setStyleSheet(u"QPushButton{\n"
"    qproperty-alignment: AlignCenter;\n"
"    background-color:#11212D;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	padding:10px;\n"
"}\n"
"QPushButton:hover{\n"
"  background-color:#4A5C6A;\n"
"}")

        self.gridLayout_3.addWidget(self.btnRegister, 14, 1, 1, 1)

        self.lineEdit_Verification = QLineEdit(self.widget_Daftar)
        self.lineEdit_Verification.setObjectName(u"lineEdit_Verification")
        self.lineEdit_Verification.setStyleSheet(u"QLineEdit{\n"
"	 qproperty-alignment: AlignCenter;\n"
"	background-color:#06141D;\n"
"    font-size: 25px;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	Padding:10px;\n"
"}\n"
"QLineEdit:focus{\n"
"    border: 2px solid rgb(25, 201, 255); \n"
"    background-color: #253745;\n"
"}")
        self.lineEdit_Verification.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout_3.addWidget(self.lineEdit_Verification, 12, 1, 1, 1)

        self.lineEdit_Email = QLineEdit(self.widget_Daftar)
        self.lineEdit_Email.setObjectName(u"lineEdit_Email")
        self.lineEdit_Email.setStyleSheet(u"QLineEdit{\n"
"	 qproperty-alignment: AlignCenter;\n"
"	background-color:#06141D;\n"
"    font-size: 25px;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	Padding:10px;\n"
"}\n"
"QLineEdit:focus{\n"
"    border: 2px solid rgb(25, 201, 255); \n"
"    background-color: #253745;\n"
"}")

        self.gridLayout_3.addWidget(self.lineEdit_Email, 6, 1, 1, 1)

        self.label_4 = QLabel(self.widget_Daftar)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMaximumSize(QSize(16777215, 50))
        self.label_4.setStyleSheet(u"QLabel{\n"
"    qproperty-alignment: AlignCenter;\n"
"    color: white;\n"
"    background-color: none;\n"
"    font-size: 50px;\n"
"font-weight:bold;\n"
"\n"
"    border-radius: 10px;\n"
"}")

        self.gridLayout_3.addWidget(self.label_4, 1, 1, 1, 1)

        self.verticalSpacer_8 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_3.addItem(self.verticalSpacer_8, 17, 1, 1, 1)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout_3.addItem(self.verticalSpacer_6, 2, 1, 1, 1)

        self.horizontalSpacer_5 = QSpacerItem(32, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer_5, 8, 0, 1, 1)

        self.label_9 = QLabel(self.widget_Daftar)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setStyleSheet(u"QLabel{\n"
"    qproperty-alignment: 'AlignLeft';\n"
"    color: white;\n"
"    background-color: none;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"    border-radius: 10px;\n"
"}")

        self.gridLayout_3.addWidget(self.label_9, 11, 1, 1, 1)

        self.lineEdit_Username = QLineEdit(self.widget_Daftar)
        self.lineEdit_Username.setObjectName(u"lineEdit_Username")
        self.lineEdit_Username.setStyleSheet(u"QLineEdit{\n"
"	 qproperty-alignment: AlignCenter;\n"
"	background-color:#06141D;\n"
"    font-size: 25px;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	Padding:10px;\n"
"}\n"
"QLineEdit:focus{\n"
"    border: 2px solid rgb(25, 201, 255); \n"
"    background-color: #253745;\n"
"}")

        self.gridLayout_3.addWidget(self.lineEdit_Username, 8, 1, 1, 1)

        self.label_5 = QLabel(self.widget_Daftar)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMaximumSize(QSize(200, 30))
        self.label_5.setStyleSheet(u"QLabel{\n"
"    qproperty-alignment: 'AlignLeft';\n"
"    color: white;\n"
"    background-color: none;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"    border-radius: 10px;\n"
"}")

        self.gridLayout_3.addWidget(self.label_5, 7, 1, 1, 1)

        self.lineEdit_NamaLengkap = QLineEdit(self.widget_Daftar)
        self.lineEdit_NamaLengkap.setObjectName(u"lineEdit_NamaLengkap")
        self.lineEdit_NamaLengkap.setStyleSheet(u"QLineEdit{\n"
"	 qproperty-alignment: AlignCenter;\n"
"	background-color:#06141D;\n"
"    font-size: 25px;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	Padding:10px;\n"
"}\n"
"QLineEdit:focus{\n"
"    border: 2px solid rgb(25, 201, 255); \n"
"    background-color: #253745;\n"
"}")

        self.gridLayout_3.addWidget(self.lineEdit_NamaLengkap, 4, 1, 1, 1)

        self.label_6 = QLabel(self.widget_Daftar)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(200, 30))
        self.label_6.setStyleSheet(u"QLabel{\n"
"    qproperty-alignment: 'AlignLeft';\n"
"    color: white;\n"
"    background-color: none;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"    border-radius: 10px;\n"
"}")

        self.gridLayout_3.addWidget(self.label_6, 9, 1, 1, 1)

        self.verticalSpacer_10 = QSpacerItem(20, 13, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_3.addItem(self.verticalSpacer_10, 0, 1, 1, 1)

        self.label_8 = QLabel(self.widget_Daftar)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setStyleSheet(u"QLabel{\n"
"    qproperty-alignment: 'AlignLeft';\n"
"    color: white;\n"
"    background-color: none;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"    border-radius: 10px;\n"
"}")

        self.gridLayout_3.addWidget(self.label_8, 5, 1, 1, 1)

        self.horizontalSpacer_4 = QSpacerItem(32, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer_4, 8, 2, 1, 1)

        self.label_7 = QLabel(self.widget_Daftar)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"QLabel{\n"
"    qproperty-alignment: 'AlignLeft';\n"
"    color: white;\n"
"    background-color: none;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"    border-radius: 10px;\n"
"}")

        self.gridLayout_3.addWidget(self.label_7, 3, 1, 1, 1)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_3.addItem(self.verticalSpacer_3, 15, 1, 1, 1)


        self.gridLayout_4.addWidget(self.widget_Daftar, 0, 0, 1, 1)

        self.stackedWidget_Utama.addWidget(self.Page_Daftar)
        self.Page_Login = QWidget()
        self.Page_Login.setObjectName(u"Page_Login")
        self.gridLayout = QGridLayout(self.Page_Login)
        self.gridLayout.setObjectName(u"gridLayout")
        self.widget_Login = QWidget(self.Page_Login)
        self.widget_Login.setObjectName(u"widget_Login")
        self.widget_Login.setMaximumSize(QSize(450, 600))
        self.widget_Login.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:15px;\n"
"}")
        self.gridLayout_2 = QGridLayout(self.widget_Login)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalSpacer_9 = QSpacerItem(20, 13, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout_2.addItem(self.verticalSpacer_9, 0, 1, 1, 1)

        self.label_3 = QLabel(self.widget_Login)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMaximumSize(QSize(200, 30))
        self.label_3.setStyleSheet(u"QLabel{\n"
"    qproperty-alignment: 'AlignLeft';\n"
"    color: white;\n"
"    background-color: none;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"    border-radius: 10px;\n"
"}")

        self.gridLayout_2.addWidget(self.label_3, 3, 1, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(32, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_3, 4, 0, 1, 1)

        self.btnDaftar = QPushButton(self.widget_Login)
        self.btnDaftar.setObjectName(u"btnDaftar")
        self.btnDaftar.setStyleSheet(u"QPushButton{\n"
"    qproperty-alignment: AlignCenter;\n"
"    background-color:#11212D;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	padding:10px;\n"
"}\n"
"QPushButton:hover{\n"
"  background-color:#4A5C6A;\n"
"}")
        self.btnDaftar.setCheckable(False)

        self.gridLayout_2.addWidget(self.btnDaftar, 8, 1, 1, 1)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout_2.addItem(self.verticalSpacer_4, 2, 1, 1, 1)

        self.lineEdit_LoginUsername = QLineEdit(self.widget_Login)
        self.lineEdit_LoginUsername.setObjectName(u"lineEdit_LoginUsername")
        self.lineEdit_LoginUsername.setStyleSheet(u"QLineEdit{\n"
"	 qproperty-alignment: AlignCenter;\n"
"	background-color:#06141D;\n"
"    font-size: 25px;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	Padding:10px;\n"
"}\n"
"QLineEdit:focus{\n"
"    border: 2px solid rgb(25, 201, 255); \n"
"    background-color: #253745;\n"
"}")

        self.gridLayout_2.addWidget(self.lineEdit_LoginUsername, 4, 1, 1, 1)

        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout_2.addItem(self.verticalSpacer_5, 7, 1, 1, 1)

        self.label = QLabel(self.widget_Login)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(16777215, 50))
        self.label.setStyleSheet(u"QLabel{\n"
"    qproperty-alignment: AlignCenter;\n"
"    color: white;\n"
"    background-color: none;\n"
"    font-size: 50px;\n"
"	font-weight:bold;\n"
"    border-radius: 10px;\n"
"}")

        self.gridLayout_2.addWidget(self.label, 1, 1, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(32, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_2, 4, 2, 1, 1)

        self.lineEdit_LoginPassword = QLineEdit(self.widget_Login)
        self.lineEdit_LoginPassword.setObjectName(u"lineEdit_LoginPassword")
        self.lineEdit_LoginPassword.setStyleSheet(u"QLineEdit{\n"
"	 qproperty-alignment: AlignCenter;\n"
"	background-color:#06141D;\n"
"    font-size: 25px;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	Padding:10px;\n"
"}\n"
"QLineEdit:focus{\n"
"    border: 2px solid rgb(25, 201, 255); \n"
"    background-color: #253745;\n"
"}")
        self.lineEdit_LoginPassword.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout_2.addWidget(self.lineEdit_LoginPassword, 6, 1, 1, 1)

        self.label_2 = QLabel(self.widget_Login)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(200, 30))
        self.label_2.setStyleSheet(u"QLabel{\n"
"    qproperty-alignment: 'AlignLeft';\n"
"    color: white;\n"
"    background-color: none;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"    border-radius: 10px;\n"
"}")

        self.gridLayout_2.addWidget(self.label_2, 5, 1, 1, 1)

        self.btnLogin = QPushButton(self.widget_Login)
        self.btnLogin.setObjectName(u"btnLogin")
        self.btnLogin.setStyleSheet(u"QPushButton{\n"
"    qproperty-alignment: AlignCenter;\n"
"    background-color:#11212D;\n"
"    font-size: 20px;\n"
"	font-weight:bold;\n"
"	border-radius: 10px;\n"
"	color:white;\n"
"	padding:10px;\n"
"}\n"
"QPushButton:hover{\n"
"  background-color:#4A5C6A;\n"
"}")

        self.gridLayout_2.addWidget(self.btnLogin, 9, 1, 1, 1)


        self.gridLayout.addWidget(self.widget_Login, 0, 0, 1, 1)

        self.stackedWidget_Utama.addWidget(self.Page_Login)

        self.horizontalLayout_6.addWidget(self.stackedWidget_Utama)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1920, 25))
        MainWindow.setMenuBar(self.menubar)
        QWidget.setTabOrder(self.lineEdit_LoginUsername, self.lineEdit_LoginPassword)
        QWidget.setTabOrder(self.lineEdit_LoginPassword, self.btnDaftar)
        QWidget.setTabOrder(self.btnDaftar, self.btnLogin)
        QWidget.setTabOrder(self.btnLogin, self.lineEdit_NamaLengkap)
        QWidget.setTabOrder(self.lineEdit_NamaLengkap, self.lineEdit_Email)
        QWidget.setTabOrder(self.lineEdit_Email, self.lineEdit_Username)
        QWidget.setTabOrder(self.lineEdit_Username, self.lineEdit_Password)
        QWidget.setTabOrder(self.lineEdit_Password, self.lineEdit_Verification)
        QWidget.setTabOrder(self.lineEdit_Verification, self.btnRegister)
        QWidget.setTabOrder(self.btnRegister, self.btnBeranda1)
        QWidget.setTabOrder(self.btnBeranda1, self.btnCatatan1)
        QWidget.setTabOrder(self.btnCatatan1, self.btn_Logout1)
        QWidget.setTabOrder(self.btn_Logout1, self.scrollArea_FolderMateri)
        QWidget.setTabOrder(self.scrollArea_FolderMateri, self.scrollArea_JudulMateri)

        self.retranslateUi(MainWindow)

        self.stackedWidget_Utama.setCurrentIndex(0)
        self.stackedWidget_Sidebar.setCurrentIndex(1)
        self.stackedWidget_Materi.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.btnBeranda1.setText(QCoreApplication.translate("MainWindow", u"Beranda", None))
        self.btnMateri1.setText(QCoreApplication.translate("MainWindow", u"Materi", None))
        self.btnCatatan1.setText(QCoreApplication.translate("MainWindow", u"Catatan", None))
        self.btnQuis.setText(QCoreApplication.translate("MainWindow", u"Quis", None))
        self.btn_Logout1.setText(QCoreApplication.translate("MainWindow", u"Logout", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u" Materi", None))
        self.btn_Catatan2_2.setText(QCoreApplication.translate("MainWindow", u" Catatan", None))
        self.btnTambahCatatan.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.btnBeranda2_3.setText(QCoreApplication.translate("MainWindow", u"Beranda", None))
        self.LabelQuis.setText(QCoreApplication.translate("MainWindow", u"Quis", None))
        self.judul_input.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Isi judul  ...", None))
        self.editor.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Tulis isi catatan ...", None))
        self.btn_Simpan_Catatan_dan_edit.setText(QCoreApplication.translate("MainWindow", u"Simpan", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Welcome to the Informatics Learning Platform", None))
        self.btnKembali.setText(QCoreApplication.translate("MainWindow", u"Kembali", None))
        self.btnRegister.setText(QCoreApplication.translate("MainWindow", u"Submit", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"REGISTER", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"verification", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Username", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Password", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Email", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Nama Lengkap", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Username", None))
        self.btnDaftar.setText(QCoreApplication.translate("MainWindow", u"Daftar", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"LOGIN", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Password", None))
        self.btnLogin.setText(QCoreApplication.translate("MainWindow", u"Submit", None))
    # retranslateUi


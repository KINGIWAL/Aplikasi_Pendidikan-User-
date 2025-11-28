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
        MainWindow.resize(1657, 978)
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
        self.btnSideBarSmall = QPushButton(self.SideBarSmall)
        self.btnSideBarSmall.setObjectName(u"btnSideBarSmall")
        self.btnSideBarSmall.setMaximumSize(QSize(16777215, 50))
        self.btnSideBarSmall.setStyleSheet(u"QPushButton {\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding : 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        icon = QIcon()
        icon.addFile(u"../../Assets/menu_24dp_E3E3E3_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnSideBarSmall.setIcon(icon)
        self.btnSideBarSmall.setIconSize(QSize(30, 30))
        self.btnSideBarSmall.setCheckable(True)
        self.btnSideBarSmall.setChecked(False)

        self.verticalLayout_10.addWidget(self.btnSideBarSmall)

        self.btnBeranda1 = QPushButton(self.SideBarSmall)
        self.btnBeranda1.setObjectName(u"btnBeranda1")
        self.btnBeranda1.setMaximumSize(QSize(16777215, 60))
        self.btnBeranda1.setStyleSheet(u"QPushButton {\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding : 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        icon1 = QIcon()
        icon1.addFile(u"../../Assets/home_24dp_E3E3E3_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnBeranda1.setIcon(icon1)
        self.btnBeranda1.setIconSize(QSize(30, 30))

        self.verticalLayout_10.addWidget(self.btnBeranda1)

        self.btnMateri1 = QPushButton(self.SideBarSmall)
        self.btnMateri1.setObjectName(u"btnMateri1")
        self.btnMateri1.setMaximumSize(QSize(16777215, 60))
        self.btnMateri1.setStyleSheet(u"QPushButton {\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding : 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        icon2 = QIcon()
        icon2.addFile(u"../../Assets/chat_24dp_E3E3E3_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnMateri1.setIcon(icon2)
        self.btnMateri1.setIconSize(QSize(30, 30))

        self.verticalLayout_10.addWidget(self.btnMateri1)

        self.btnCatatan1 = QPushButton(self.SideBarSmall)
        self.btnCatatan1.setObjectName(u"btnCatatan1")
        self.btnCatatan1.setMaximumSize(QSize(16777215, 60))
        self.btnCatatan1.setStyleSheet(u"QPushButton {\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding : 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        icon3 = QIcon()
        icon3.addFile(u"../../Assets/note_alt_24dp_E3E3E3_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnCatatan1.setIcon(icon3)
        self.btnCatatan1.setIconSize(QSize(30, 30))

        self.verticalLayout_10.addWidget(self.btnCatatan1)

        self.verticalSpacer_2 = QSpacerItem(20, 500, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_10.addItem(self.verticalSpacer_2)

        self.btn_Logout1 = QPushButton(self.SideBarSmall)
        self.btn_Logout1.setObjectName(u"btn_Logout1")
        self.btn_Logout1.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        icon4 = QIcon()
        icon4.addFile(u"../../Assets/logout_24dp_E3E3E3_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_Logout1.setIcon(icon4)
        self.btn_Logout1.setIconSize(QSize(30, 30))

        self.verticalLayout_10.addWidget(self.btn_Logout1)


        self.horizontalLayout_8.addWidget(self.SideBarSmall)

        self.SideBarFull = QWidget(self.widget)
        self.SideBarFull.setObjectName(u"SideBarFull")
        self.SideBarFull.setMaximumSize(QSize(1000, 16777215))
        self.SideBarFull.setStyleSheet(u"QWidget{\n"
"background-color:rgb(19, 46, 53);\n"
"border-radius:12px;\n"
"}")
        self.verticalLayout_7 = QVBoxLayout(self.SideBarFull)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(10, -1, -1, -1)
        self.btnSideBarFull = QPushButton(self.SideBarFull)
        self.btnSideBarFull.setObjectName(u"btnSideBarFull")
        self.btnSideBarFull.setMaximumSize(QSize(51, 50))
        self.btnSideBarFull.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.btnSideBarFull.setIcon(icon)
        self.btnSideBarFull.setIconSize(QSize(30, 30))
        self.btnSideBarFull.setCheckable(True)
        self.btnSideBarFull.setChecked(False)

        self.verticalLayout_7.addWidget(self.btnSideBarFull)

        self.btnBeranda2 = QPushButton(self.SideBarFull)
        self.btnBeranda2.setObjectName(u"btnBeranda2")
        self.btnBeranda2.setMaximumSize(QSize(16777215, 60))
        self.btnBeranda2.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.btnBeranda2.setIcon(icon1)
        self.btnBeranda2.setIconSize(QSize(30, 30))

        self.verticalLayout_7.addWidget(self.btnBeranda2)

        self.btnMateri2 = QPushButton(self.SideBarFull)
        self.btnMateri2.setObjectName(u"btnMateri2")
        self.btnMateri2.setMaximumSize(QSize(127, 60))
        self.btnMateri2.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.btnMateri2.setIcon(icon2)
        self.btnMateri2.setIconSize(QSize(30, 30))

        self.verticalLayout_7.addWidget(self.btnMateri2)

        self.btnCatatan2 = QPushButton(self.SideBarFull)
        self.btnCatatan2.setObjectName(u"btnCatatan2")
        self.btnCatatan2.setMaximumSize(QSize(10000, 60))
        self.btnCatatan2.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.btnCatatan2.setIcon(icon3)
        self.btnCatatan2.setIconSize(QSize(30, 30))

        self.verticalLayout_7.addWidget(self.btnCatatan2)

        self.verticalSpacer = QSpacerItem(20, 479, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_7.addItem(self.verticalSpacer)

        self.btn_Logout2 = QPushButton(self.SideBarFull)
        self.btn_Logout2.setObjectName(u"btn_Logout2")
        self.btn_Logout2.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.btn_Logout2.setIcon(icon4)
        self.btn_Logout2.setIconSize(QSize(30, 30))

        self.verticalLayout_7.addWidget(self.btn_Logout2)


        self.horizontalLayout_8.addWidget(self.SideBarFull)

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
        self.pushButton_3.setIcon(icon2)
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
        self.btn_Catatan2_2.setIcon(icon3)
        self.btn_Catatan2_2.setIconSize(QSize(30, 30))

        self.verticalLayout_19.addWidget(self.btn_Catatan2_2)

        self.scrollArea_Catatan = QScrollArea(self.page_Catatan_2)
        self.scrollArea_Catatan.setObjectName(u"scrollArea_Catatan")
        self.scrollArea_Catatan.setMaximumSize(QSize(350, 16777215))
        self.scrollArea_Catatan.setStyleSheet(u"QScrollArea{\n"
"background-color: rgba(0,0,0,0);\n"
"}")
        self.scrollArea_Catatan.setWidgetResizable(True)
        self.scrollAreaWidget_Catatan = QWidget()
        self.scrollAreaWidget_Catatan.setObjectName(u"scrollAreaWidget_Catatan")
        self.scrollAreaWidget_Catatan.setGeometry(QRect(0, 0, 172, 791))
        self.verticalLayout_24 = QVBoxLayout(self.scrollAreaWidget_Catatan)
        self.verticalLayout_24.setSpacing(1)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_24.setSizeConstraint(QLayout.SizeConstraint.SetMaximumSize)
        self.verticalLayout_24.setContentsMargins(-1, 0, -1, -1)
        self.verticalLayout_Catatan = QVBoxLayout()
        self.verticalLayout_Catatan.setObjectName(u"verticalLayout_Catatan")
        self.pushButton = QPushButton(self.scrollAreaWidget_Catatan)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setStyleSheet(u"            QPushButton{\n"
"                    background-color:rgb(19, 46, 53);\n"
"                    border-radius:3px;\n"
"                    color :White;\n"
"                    font-weight:bold;\n"
"                    font-size:20px;\n"
"                    padding: 7px;\n"
"                    border: 2px solid Gray;\n"
"\n"
"            }\n"
"            QPushButton:hover{\n"
"                    background-color:#0D1F23;\n"
"                    border-color: rgb(76, 255, 228);\n"
"                    font-size:18px;\n"
"            }")

        self.verticalLayout_Catatan.addWidget(self.pushButton)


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
        self.btnBeranda2_3.setIcon(icon1)
        self.btnBeranda2_3.setIconSize(QSize(30, 30))

        self.verticalLayout_22.addWidget(self.btnBeranda2_3)

        self.verticalLayout_21 = QVBoxLayout()
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")

        self.verticalLayout_22.addLayout(self.verticalLayout_21)

        self.stackedWidget_Sidebar.addWidget(self.page_Beranda2)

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
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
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
"background-color:rgb(19, 46, 53);\n"
"border-radius:12px;\n"
"}")
        self.verticalLayout = QVBoxLayout(self.widgetSubBabMateri)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.Search_Profile = QWidget(self.widgetSubBabMateri)
        self.Search_Profile.setObjectName(u"Search_Profile")
        self.Search_Profile.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
"}")
        self.horizontalLayout_9 = QHBoxLayout(self.Search_Profile)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.pushButton_17 = QPushButton(self.Search_Profile)
        self.pushButton_17.setObjectName(u"pushButton_17")
        self.pushButton_17.setStyleSheet(u"QPushButton{\n"
"	padding:4px;\n"
"}\n"
"QPushButton:hover{\n"
"	background-color:#4A5C6A;\n"
"}")
        icon5 = QIcon()
        icon5.addFile(u"../../Assets/search_24dp_E3E3E3_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_17.setIcon(icon5)
        self.pushButton_17.setIconSize(QSize(30, 30))

        self.horizontalLayout_9.addWidget(self.pushButton_17)

        self.lineEdit = QLineEdit(self.Search_Profile)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setStyleSheet(u"QLineEdit{\n"
"background-color: rgba(0,0,0, 90);\n"
"	border-radius:12px;\n"
"	font-size:18px;\n"
"	padding :5px;\n"
"	color:white;\n"
"}")

        self.horizontalLayout_9.addWidget(self.lineEdit)


        self.verticalLayout.addWidget(self.Search_Profile)

        self.scrollArea_JudulMateri = QScrollArea(self.widgetSubBabMateri)
        self.scrollArea_JudulMateri.setObjectName(u"scrollArea_JudulMateri")
        self.scrollArea_JudulMateri.setWidgetResizable(True)
        self.scrollArea_JudulMateri.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 24, 24))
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
"   font-size:16px;\n"
"   font-weight:bold;\n"
"   border-radius:3px;\n"
"   color:white;\n"
"}")

        self.verticalLayout_12.addWidget(self.judul_input)

        self.editor = QTextEdit(self.widget_7)
        self.editor.setObjectName(u"editor")
        self.editor.setStyleSheet(u"QTextEdit{\n"
"	background-color:#4d6768;\n"
"	padding:10px;\n"
"	font-size:14px;\n"
"    color:white;\n"
"}")

        self.verticalLayout_12.addWidget(self.editor)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.btn_Delete_Catatan = QPushButton(self.widget_7)
        self.btn_Delete_Catatan.setObjectName(u"btn_Delete_Catatan")
        self.btn_Delete_Catatan.setStyleSheet(u"            QPushButton{\n"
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

        self.horizontalLayout_19.addWidget(self.btn_Delete_Catatan)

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
        self.horizontalLayout_4 = QHBoxLayout(self.page_Beranda)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.pushButton_18 = QPushButton(self.page_Beranda)
        self.pushButton_18.setObjectName(u"pushButton_18")

        self.horizontalLayout_4.addWidget(self.pushButton_18)

        self.stackedWidget_Materi.addWidget(self.page_Beranda)

        self.verticalLayout_4.addWidget(self.stackedWidget_Materi)


        self.horizontalLayout_2.addLayout(self.verticalLayout_4)

        self.stackedWidget_Utama.addWidget(self.Page_Main)
        self.page_Admin = QWidget()
        self.page_Admin.setObjectName(u"page_Admin")
        self.horizontalLayout_18 = QHBoxLayout(self.page_Admin)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setSpacing(7)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setSizeConstraint(QLayout.SizeConstraint.SetMaximumSize)
        self.horizontalLayout_16.setContentsMargins(8, 11, -1, -1)
        self.widget_4 = QWidget(self.page_Admin)
        self.widget_4.setObjectName(u"widget_4")
        self.widget_4.setMaximumSize(QSize(450, 16777215))
        self.widget_4.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
"}")
        self.horizontalLayout_17 = QHBoxLayout(self.widget_4)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalLayout_17.setContentsMargins(0, 11, -1, 11)
        self.SideBarSmall_2 = QWidget(self.widget_4)
        self.SideBarSmall_2.setObjectName(u"SideBarSmall_2")
        self.SideBarSmall_2.setStyleSheet(u"QWidget{\n"
"background-color:rgb(19, 46, 53);\n"
"border-radius:12px;\n"
"}")
        self.verticalLayout_15 = QVBoxLayout(self.SideBarSmall_2)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(11, -1, -1, -1)
        self.btnSideBarSmall_2 = QPushButton(self.SideBarSmall_2)
        self.btnSideBarSmall_2.setObjectName(u"btnSideBarSmall_2")
        self.btnSideBarSmall_2.setMaximumSize(QSize(16777215, 50))
        self.btnSideBarSmall_2.setStyleSheet(u"QPushButton {\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding : 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.btnSideBarSmall_2.setIcon(icon)
        self.btnSideBarSmall_2.setIconSize(QSize(30, 30))
        self.btnSideBarSmall_2.setCheckable(True)
        self.btnSideBarSmall_2.setChecked(False)

        self.verticalLayout_15.addWidget(self.btnSideBarSmall_2)

        self.btnBeranda1_2 = QPushButton(self.SideBarSmall_2)
        self.btnBeranda1_2.setObjectName(u"btnBeranda1_2")
        self.btnBeranda1_2.setMaximumSize(QSize(16777215, 60))
        self.btnBeranda1_2.setStyleSheet(u"QPushButton {\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding : 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.btnBeranda1_2.setIcon(icon1)
        self.btnBeranda1_2.setIconSize(QSize(30, 30))

        self.verticalLayout_15.addWidget(self.btnBeranda1_2)

        self.pushButton_9 = QPushButton(self.SideBarSmall_2)
        self.pushButton_9.setObjectName(u"pushButton_9")
        self.pushButton_9.setMaximumSize(QSize(16777215, 60))
        self.pushButton_9.setStyleSheet(u"QPushButton {\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding : 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.pushButton_9.setIcon(icon3)
        self.pushButton_9.setIconSize(QSize(30, 30))

        self.verticalLayout_15.addWidget(self.pushButton_9)

        self.pushButton_33 = QPushButton(self.SideBarSmall_2)
        self.pushButton_33.setObjectName(u"pushButton_33")
        self.pushButton_33.setMaximumSize(QSize(16777215, 60))
        self.pushButton_33.setStyleSheet(u"QPushButton {\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding : 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.pushButton_33.setIcon(icon2)
        self.pushButton_33.setIconSize(QSize(30, 30))

        self.verticalLayout_15.addWidget(self.pushButton_33)

        self.verticalSpacer_12 = QSpacerItem(20, 500, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_15.addItem(self.verticalSpacer_12)

        self.pushButton_34 = QPushButton(self.SideBarSmall_2)
        self.pushButton_34.setObjectName(u"pushButton_34")
        self.pushButton_34.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.pushButton_34.setIcon(icon4)
        self.pushButton_34.setIconSize(QSize(30, 30))

        self.verticalLayout_15.addWidget(self.pushButton_34)


        self.horizontalLayout_17.addWidget(self.SideBarSmall_2)

        self.SideBarFull_2 = QWidget(self.widget_4)
        self.SideBarFull_2.setObjectName(u"SideBarFull_2")
        self.SideBarFull_2.setMaximumSize(QSize(1000, 16777215))
        self.SideBarFull_2.setStyleSheet(u"QWidget{\n"
"background-color:rgb(19, 46, 53);\n"
"border-radius:12px;\n"
"}")
        self.verticalLayout_16 = QVBoxLayout(self.SideBarFull_2)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(10, -1, -1, -1)
        self.btnSideBarFull_2 = QPushButton(self.SideBarFull_2)
        self.btnSideBarFull_2.setObjectName(u"btnSideBarFull_2")
        self.btnSideBarFull_2.setMaximumSize(QSize(51, 50))
        self.btnSideBarFull_2.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.btnSideBarFull_2.setIcon(icon)
        self.btnSideBarFull_2.setIconSize(QSize(30, 30))
        self.btnSideBarFull_2.setCheckable(True)
        self.btnSideBarFull_2.setChecked(False)

        self.verticalLayout_16.addWidget(self.btnSideBarFull_2)

        self.btnBeranda2_2 = QPushButton(self.SideBarFull_2)
        self.btnBeranda2_2.setObjectName(u"btnBeranda2_2")
        self.btnBeranda2_2.setMaximumSize(QSize(16777215, 60))
        self.btnBeranda2_2.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.btnBeranda2_2.setIcon(icon1)
        self.btnBeranda2_2.setIconSize(QSize(30, 30))

        self.verticalLayout_16.addWidget(self.btnBeranda2_2)

        self.pushButton_4 = QPushButton(self.SideBarFull_2)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setMaximumSize(QSize(110, 60))
        self.pushButton_4.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.pushButton_4.setIcon(icon3)
        self.pushButton_4.setIconSize(QSize(30, 30))

        self.verticalLayout_16.addWidget(self.pushButton_4)

        self.pushButton_2 = QPushButton(self.SideBarFull_2)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMaximumSize(QSize(121, 60))
        self.pushButton_2.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.pushButton_2.setIcon(icon2)
        self.pushButton_2.setIconSize(QSize(30, 30))

        self.verticalLayout_16.addWidget(self.pushButton_2)

        self.verticalSpacer_13 = QSpacerItem(20, 479, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_16.addItem(self.verticalSpacer_13)

        self.pushButton_35 = QPushButton(self.SideBarFull_2)
        self.pushButton_35.setObjectName(u"pushButton_35")
        self.pushButton_35.setStyleSheet(u"QPushButton {\n"
"	qproperty-alignment: AlignLeft;\n"
"    background-color: none;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"	padding :10px;\n"
"	\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 120);\n"
"}\n"
"\n"
"\n"
"")
        self.pushButton_35.setIcon(icon4)
        self.pushButton_35.setIconSize(QSize(30, 30))

        self.verticalLayout_16.addWidget(self.pushButton_35)


        self.horizontalLayout_17.addWidget(self.SideBarFull_2)

        self.stackedWidget_2 = QStackedWidget(self.widget_4)
        self.stackedWidget_2.setObjectName(u"stackedWidget_2")
        self.stackedWidget_2.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
"}")
        self.page_13 = QWidget()
        self.page_13.setObjectName(u"page_13")
        self.verticalLayout_17 = QVBoxLayout(self.page_13)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.pushButton_36 = QPushButton(self.page_13)
        self.pushButton_36.setObjectName(u"pushButton_36")
        self.pushButton_36.setStyleSheet(u"QPushButton {\n"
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
        icon6 = QIcon()
        icon6.addFile(u"../../Assets/support_agent_24dp_E3E3E3_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_36.setIcon(icon6)
        self.pushButton_36.setIconSize(QSize(40, 40))

        self.verticalLayout_17.addWidget(self.pushButton_36)

        self.scrollArea_2 = QScrollArea(self.page_13)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setMaximumSize(QSize(350, 16777215))
        self.scrollArea_2.setStyleSheet(u"QScrollArea{\n"
"background-color: rgba(0,0,0,0);\n"
"}")
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_5 = QWidget()
        self.scrollAreaWidgetContents_5.setObjectName(u"scrollAreaWidgetContents_5")
        self.scrollAreaWidgetContents_5.setGeometry(QRect(0, 0, 174, 781))
        self.verticalLayout_18 = QVBoxLayout(self.scrollAreaWidgetContents_5)
        self.verticalLayout_18.setSpacing(1)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setSizeConstraint(QLayout.SizeConstraint.SetMaximumSize)
        self.verticalLayout_18.setContentsMargins(-1, 0, -1, -1)
        self.btnHTML_2 = QPushButton(self.scrollAreaWidgetContents_5)
        self.btnHTML_2.setObjectName(u"btnHTML_2")
        self.btnHTML_2.setStyleSheet(u"QPushButton{\n"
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

        self.verticalLayout_18.addWidget(self.btnHTML_2)

        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_5)

        self.verticalLayout_17.addWidget(self.scrollArea_2)

        self.stackedWidget_2.addWidget(self.page_13)
        self.page_14 = QWidget()
        self.page_14.setObjectName(u"page_14")
        self.stackedWidget_2.addWidget(self.page_14)

        self.horizontalLayout_17.addWidget(self.stackedWidget_2)


        self.horizontalLayout_16.addWidget(self.widget_4)


        self.horizontalLayout_18.addLayout(self.horizontalLayout_16)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(-1, -1, 6, -1)
        self.stackedWidget_Materi_2 = QStackedWidget(self.page_Admin)
        self.stackedWidget_Materi_2.setObjectName(u"stackedWidget_Materi_2")
        self.stackedWidget_Materi_2.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
"}")
        self.page_Materi = QWidget()
        self.page_Materi.setObjectName(u"page_Materi")
        self.page_Materi.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"border-radius:12px;\n"
"}")
        self.verticalLayout_9 = QVBoxLayout(self.page_Materi)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.scrollArea_3 = QScrollArea(self.page_Materi)
        self.scrollArea_3.setObjectName(u"scrollArea_3")
        self.scrollArea_3.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 186, 586))
        self.verticalLayout_11 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.widget_6 = QWidget(self.scrollAreaWidgetContents)
        self.widget_6.setObjectName(u"widget_6")
        self.widget_6.setMaximumSize(QSize(16777215, 123))
        self.widget_6.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"	border-radius:12px;\n"
"	font-size:18px;\n"
"	padding :5px;\n"
"	color:white;\n"
"}")
        self.verticalLayout_14 = QVBoxLayout(self.widget_6)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.label_14 = QLabel(self.widget_6)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setStyleSheet(u"QLabel {\n"
"	background-color: rgba(0,0,0,0);\n"
"	color:white;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"}\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_14.addWidget(self.label_14)

        self.lineEdit_NamaFolder = QLineEdit(self.widget_6)
        self.lineEdit_NamaFolder.setObjectName(u"lineEdit_NamaFolder")
        self.lineEdit_NamaFolder.setStyleSheet(u"QLineEdit{\n"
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

        self.verticalLayout_14.addWidget(self.lineEdit_NamaFolder)


        self.verticalLayout_11.addWidget(self.widget_6)

        self.widget_5 = QWidget(self.scrollAreaWidgetContents)
        self.widget_5.setObjectName(u"widget_5")
        self.widget_5.setMaximumSize(QSize(16777215, 500))
        self.widget_5.setStyleSheet(u"QWidget{\n"
"background-color: rgba(0,0,0, 90);\n"
"	border-radius:12px;\n"
"	font-size:18px;\n"
"	padding :5px;\n"
"	color:white;\n"
"}")
        self.verticalLayout_13 = QVBoxLayout(self.widget_5)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.label_11 = QLabel(self.widget_5)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMaximumSize(QSize(16777215, 36))
        self.label_11.setStyleSheet(u"QLabel {\n"
"	background-color: rgba(0,0,0,0);\n"
"	color:white;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"}\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_13.addWidget(self.label_11)

        self.lineEdit_Judul = QLineEdit(self.widget_5)
        self.lineEdit_Judul.setObjectName(u"lineEdit_Judul")
        self.lineEdit_Judul.setStyleSheet(u"QLineEdit{\n"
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

        self.verticalLayout_13.addWidget(self.lineEdit_Judul)

        self.label_10 = QLabel(self.widget_5)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setMaximumSize(QSize(16777215, 36))
        self.label_10.setStyleSheet(u"QLabel {\n"
"	background-color: rgba(0,0,0,0);\n"
"	color:white;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"}\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_13.addWidget(self.label_10)

        self.lineEdit_Materi = QLineEdit(self.widget_5)
        self.lineEdit_Materi.setObjectName(u"lineEdit_Materi")
        self.lineEdit_Materi.setStyleSheet(u"QLineEdit{\n"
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

        self.verticalLayout_13.addWidget(self.lineEdit_Materi)

        self.label_12 = QLabel(self.widget_5)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMaximumSize(QSize(16777215, 36))
        self.label_12.setStyleSheet(u"QLabel {\n"
"	background-color: rgba(0,0,0,0);\n"
"	color:white;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"}\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_13.addWidget(self.label_12)

        self.lineEdit_Contoh = QLineEdit(self.widget_5)
        self.lineEdit_Contoh.setObjectName(u"lineEdit_Contoh")
        self.lineEdit_Contoh.setStyleSheet(u"QLineEdit{\n"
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

        self.verticalLayout_13.addWidget(self.lineEdit_Contoh)

        self.label_13 = QLabel(self.widget_5)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setMaximumSize(QSize(16777215, 37))
        self.label_13.setStyleSheet(u"QLabel {\n"
"	background-color: rgba(0,0,0,0);\n"
"	color:white;\n"
"    border-radius: 15px;\n"
"	font-weight:bold;\n"
"	font-size:20px;\n"
"}\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_13.addWidget(self.label_13)

        self.lineEdit_Peringatan = QLineEdit(self.widget_5)
        self.lineEdit_Peringatan.setObjectName(u"lineEdit_Peringatan")
        self.lineEdit_Peringatan.setStyleSheet(u"QLineEdit{\n"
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

        self.verticalLayout_13.addWidget(self.lineEdit_Peringatan)


        self.verticalLayout_11.addWidget(self.widget_5)

        self.scrollArea_3.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_9.addWidget(self.scrollArea_3)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.pushButton_27 = QPushButton(self.page_Materi)
        self.pushButton_27.setObjectName(u"pushButton_27")
        self.pushButton_27.setStyleSheet(u"QPushButton{\n"
"	background-color:rgb(19, 46, 53);\n"
"	border-radius:15px;\n"
"	color :#AFB3B7;\n"
"	padding:15px;\n"
"	font-weight:bold;\n"
"	font-size:30px;\n"
"}\n"
"QPushButton:hover{\n"
"	background-color:#0D1F23;\n"
"}")

        self.horizontalLayout_14.addWidget(self.pushButton_27)

        self.btnSimpanMateri = QPushButton(self.page_Materi)
        self.btnSimpanMateri.setObjectName(u"btnSimpanMateri")
        self.btnSimpanMateri.setStyleSheet(u"QPushButton{\n"
"	background-color:rgb(19, 46, 53);\n"
"	border-radius:15px;\n"
"	color :#AFB3B7;\n"
"	padding:15px;\n"
"	font-weight:bold;\n"
"	font-size:30px;\n"
"}\n"
"QPushButton:hover{\n"
"	background-color:#0D1F23;\n"
"}")

        self.horizontalLayout_14.addWidget(self.btnSimpanMateri)


        self.verticalLayout_9.addLayout(self.horizontalLayout_14)

        self.stackedWidget_Materi_2.addWidget(self.page_Materi)
        self.page_StudentList = QWidget()
        self.page_StudentList.setObjectName(u"page_StudentList")
        self.horizontalLayout_15 = QHBoxLayout(self.page_StudentList)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.stackedWidget_Materi_2.addWidget(self.page_StudentList)

        self.verticalLayout_8.addWidget(self.stackedWidget_Materi_2)


        self.horizontalLayout_18.addLayout(self.verticalLayout_8)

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
        self.menubar.setGeometry(QRect(0, 0, 1657, 25))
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
        QWidget.setTabOrder(self.btnRegister, self.btnSideBarSmall)
        QWidget.setTabOrder(self.btnSideBarSmall, self.btnBeranda1)
        QWidget.setTabOrder(self.btnBeranda1, self.btnCatatan1)
        QWidget.setTabOrder(self.btnCatatan1, self.btn_Logout1)
        QWidget.setTabOrder(self.btn_Logout1, self.btnSideBarFull)
        QWidget.setTabOrder(self.btnSideBarFull, self.btnBeranda2)
        QWidget.setTabOrder(self.btnBeranda2, self.btn_Logout2)
        QWidget.setTabOrder(self.btn_Logout2, self.pushButton_17)
        QWidget.setTabOrder(self.pushButton_17, self.lineEdit)
        QWidget.setTabOrder(self.lineEdit, self.scrollArea_FolderMateri)
        QWidget.setTabOrder(self.scrollArea_FolderMateri, self.scrollArea_JudulMateri)

        self.retranslateUi(MainWindow)
        self.btnSideBarFull.toggled.connect(self.SideBarSmall.setVisible)
        self.btnSideBarFull.toggled.connect(self.SideBarFull.setHidden)
        self.btnSideBarSmall.toggled.connect(self.SideBarFull.setVisible)
        self.btnSideBarSmall.toggled.connect(self.SideBarSmall.setHidden)

        self.stackedWidget_Utama.setCurrentIndex(0)
        self.stackedWidget_Sidebar.setCurrentIndex(1)
        self.stackedWidget_Materi.setCurrentIndex(1)
        self.stackedWidget_2.setCurrentIndex(0)
        self.stackedWidget_Materi_2.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.btnSideBarSmall.setText("")
        self.btnBeranda1.setText("")
        self.btnMateri1.setText("")
        self.btnCatatan1.setText("")
        self.btn_Logout1.setText("")
        self.btnSideBarFull.setText("")
        self.btnBeranda2.setText(QCoreApplication.translate("MainWindow", u"Beranda", None))
        self.btnMateri2.setText(QCoreApplication.translate("MainWindow", u" Materi", None))
        self.btnCatatan2.setText(QCoreApplication.translate("MainWindow", u" Catatan", None))
        self.btn_Logout2.setText(QCoreApplication.translate("MainWindow", u"Logout", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u" Materi", None))
        self.btn_Catatan2_2.setText(QCoreApplication.translate("MainWindow", u" Catatan", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.btnBeranda2_3.setText(QCoreApplication.translate("MainWindow", u"Beranda", None))
        self.pushButton_17.setText("")
        self.judul_input.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Isi judul  ...", None))
        self.editor.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Tulis isi catatan ...", None))
        self.btn_Delete_Catatan.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.btn_Simpan_Catatan_dan_edit.setText(QCoreApplication.translate("MainWindow", u"Simpan", None))
        self.pushButton_18.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.btnSideBarSmall_2.setText("")
        self.btnBeranda1_2.setText("")
        self.pushButton_9.setText("")
        self.pushButton_33.setText("")
        self.pushButton_34.setText("")
        self.btnSideBarFull_2.setText("")
        self.btnBeranda2_2.setText(QCoreApplication.translate("MainWindow", u"Beranda", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"Materi", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Student", None))
        self.pushButton_35.setText(QCoreApplication.translate("MainWindow", u"Logout", None))
        self.pushButton_36.setText(QCoreApplication.translate("MainWindow", u"Teacher", None))
        self.btnHTML_2.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Nama Folder", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Judul", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Materi", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Contoh", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Peringatan", None))
        self.pushButton_27.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.btnSimpanMateri.setText(QCoreApplication.translate("MainWindow", u"Simpan", None))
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


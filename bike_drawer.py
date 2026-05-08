#!/usr/bin/python

import matplotlib.pylab as plt
import math
import sys
from PyQt5 import QtCore, QtWidgets
from PyQt5.QtWidgets import (QMainWindow, QWidget, QLabel, QLineEdit,
                             QPushButton, QComboBox, QGroupBox, QVBoxLayout,
                             QHBoxLayout, QGridLayout, QFrame)
from PyQt5.QtCore import QSize
from bike_database import BIKE_DATABASE, get_bike_names, get_sizes, get_geometry

# ---------- Color palette for auto-cycling ----------
COLORS = ['#e6194b', '#3cb44b', '#4363d8', '#f58231', '#911eb4',
          '#42d4f4', '#f032e6', '#bfef45', '#fabed4', '#469990',
          '#dcbeff', '#9A6324', '#800000', '#aaffc3', '#808000']


def draw_bike(chainstay_len, seat_tube_len, seat_tube_angle, reach, stack,
              wheelbase, y_rh=70, color='g', name='new bike', linewidth=2,
              head_tube_angle=73.0, head_tube_len=155):
    """Draw a simplified bike frame wireframe on the current axes.

    Parameters
    ----------
    chainstay_len : float
        Actual chainstay tube length (hypotenuse), mm.
    seat_tube_len : float
        Seat tube length (centre-to-top), mm.
    seat_tube_angle : float
        Seat tube angle from the horizontal, degrees.
    reach : float
        Horizontal distance from BB centre to head-tube top, mm.
    stack : float
        Vertical distance from BB centre to head-tube top, mm.
    wheelbase : float
        Distance between front and rear axle centres, mm.
    y_rh : float
        BB drop — vertical distance from BB to the axle line, mm.
    head_tube_angle : float
        Head tube angle from the horizontal, degrees.
    head_tube_len : float
        Head tube length, mm.
    """
    sta_rad = math.radians(seat_tube_angle)
    hta_rad = math.radians(head_tube_angle)

    # --- Key point: Bottom Bracket ---
    # Chainstay is the hypotenuse from BB to rear axle.
    # Rear axle is at (0, y_rh) and BB is at (bb_x, 0), so:
    #   chainstay² = bb_x² + y_rh²  =>  bb_x = sqrt(chainstay² - y_rh²)
    bb_x = math.sqrt(chainstay_len**2 - y_rh**2)

    # --- Seat tube top ---
    st_top_x = bb_x - seat_tube_len * math.cos(sta_rad)
    st_top_y = seat_tube_len * math.sin(sta_rad)

    # --- Head tube top (defined by stack & reach from BB) ---
    ht_top_x = bb_x + reach
    ht_top_y = stack

    # --- Head tube bottom (using head tube angle and length) ---
    # The head tube runs along the head-tube axis.  Going downward from the
    # top, the x increases and y decreases (angle from horizontal).
    ht_bot_x = ht_top_x + head_tube_len * math.cos(hta_rad)
    ht_bot_y = ht_top_y - head_tube_len * math.sin(hta_rad)

    # Chainstay: rear axle -> BB
    plt.plot([0, bb_x], [y_rh, 0], color=color, linewidth=linewidth)
    # Seat stay: rear axle -> seat tube top
    plt.plot([0, st_top_x], [y_rh, st_top_y], color=color, linewidth=linewidth)
    # Seat tube: BB -> seat tube top
    plt.plot([bb_x, st_top_x], [0, st_top_y], color=color, linewidth=linewidth)
    # Top tube: seat tube top -> head tube top
    plt.plot([st_top_x, ht_top_x], [st_top_y, ht_top_y], color=color, linewidth=linewidth)
    # Head tube: head tube top -> head tube bottom
    plt.plot([ht_top_x, ht_bot_x], [ht_top_y, ht_bot_y], color=color,
             linewidth=linewidth + 1)
    # Down tube: BB -> head tube bottom
    plt.plot([bb_x, ht_bot_x], [0, ht_bot_y], color=color, linewidth=linewidth)
    # Fork: head tube bottom -> front axle
    plt.plot([ht_bot_x, wheelbase], [ht_bot_y, y_rh], color=color,
             linewidth=linewidth, label=name)

    # Draw wheels as circles
    wheel_radius = 336  # 700c wheel ≈ 336 mm radius
    rear_circle = plt.Circle((0, y_rh), wheel_radius, color=color,
                             fill=False, linewidth=1, linestyle='--', alpha=0.3)
    front_circle = plt.Circle((wheelbase, y_rh), wheel_radius, color=color,
                              fill=False, linewidth=1, linestyle='--', alpha=0.3)
    ax = plt.gca()
    ax.add_patch(rear_circle)
    ax.add_patch(front_circle)


class MainWindow(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)

        self.setMinimumSize(QSize(620, 560))
        self.setWindowTitle("Bike Drawer v0.2 — Geometry Comparator")
        self.color_index = 0   # auto-cycle through COLORS

        # ---- Default geometry (Canyon Ultimate M) ----
        self.seat_tube_len = 520
        self.top_tube_len = 556
        self.head_tube_len = 155
        self.head_tube_angle = 73.25
        self.seat_tube_angle = 73.5
        self.chainstay_len = 405
        self.wheelbase = 988
        self.stack = 567
        self.reach = 391
        self.saddle_height = 800
        self.y_rh = 70
        self.color = COLORS[0]
        self.name = 'Canyon Ultimate CF SL  M (54)'

        central = QWidget(self)
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)

        # ===== Database selection group =====
        db_group = QGroupBox("Select from Database")
        db_layout = QGridLayout()

        db_layout.addWidget(QLabel("Bike Model:"), 0, 0)
        self.combo_bike = QComboBox()
        self.combo_bike.addItems(get_bike_names())
        self.combo_bike.currentTextChanged.connect(self._on_bike_changed)
        db_layout.addWidget(self.combo_bike, 0, 1)

        db_layout.addWidget(QLabel("Size:"), 1, 0)
        self.combo_size = QComboBox()
        db_layout.addWidget(self.combo_size, 1, 1)

        btn_load = QPushButton("Load Geometry")
        btn_load.clicked.connect(self._load_from_db)
        db_layout.addWidget(btn_load, 2, 0, 1, 2)

        db_group.setLayout(db_layout)
        main_layout.addWidget(db_group)

        # Populate sizes for first bike
        self._on_bike_changed(self.combo_bike.currentText())

        # ===== Manual geometry group =====
        geo_group = QGroupBox("Frame Geometry (mm / degrees)")
        geo_layout = QGridLayout()

        fields = [
            ("Reach:",          "reach_new",    self.reach),
            ("Stack:",          "stack_new",    self.stack),
            ("Chainstay len:",  "chain_new",    self.chainstay_len),
            ("Wheelbase:",      "wheel_new",    self.wheelbase),
            ("Seat tube len:",  "seatl_new",    self.seat_tube_len),
            ("Seat tube ang:",  "seata_new",    self.seat_tube_angle),
            ("Head tube ang:",  "htubea_new",   self.head_tube_angle),
            ("Head tube len:",  "htubel_new",   self.head_tube_len),
        ]

        for row, (label_text, attr_name, default_val) in enumerate(fields):
            geo_layout.addWidget(QLabel(label_text), row, 0)
            le = QLineEdit(str(default_val))
            setattr(self, attr_name, le)
            geo_layout.addWidget(le, row, 1)

        geo_group.setLayout(geo_layout)
        main_layout.addWidget(geo_group)

        # ===== Name & Color =====
        style_group = QGroupBox("Plot Style")
        style_layout = QGridLayout()

        style_layout.addWidget(QLabel("Bike Name:"), 0, 0)
        self.bikeName_new = QLineEdit(self.name)
        style_layout.addWidget(self.bikeName_new, 0, 1)

        style_layout.addWidget(QLabel("Color:"), 1, 0)
        self.color_new = QLineEdit(self.color)
        style_layout.addWidget(self.color_new, 1, 1)

        style_group.setLayout(style_layout)
        main_layout.addWidget(style_group)

        # ===== Buttons =====
        btn_layout = QHBoxLayout()
        btn_draw = QPushButton("Draw Bike")
        btn_draw.clicked.connect(self.draw)
        btn_layout.addWidget(btn_draw)

        btn_clear = QPushButton("Clear Plot")
        btn_clear.clicked.connect(self.clear_plot)
        btn_layout.addWidget(btn_clear)

        main_layout.addLayout(btn_layout)

    # ---- Database helpers ----
    def _on_bike_changed(self, bike_name):
        """Repopulate the size combo when bike model changes."""
        self.combo_size.clear()
        self.combo_size.addItems(get_sizes(bike_name))

    def _load_from_db(self):
        """Load selected bike+size geometry into the text fields."""
        bike_name = self.combo_bike.currentText()
        size = self.combo_size.currentText()
        geo = get_geometry(bike_name, size)
        if geo is None:
            print(f"No geometry found for {bike_name} / {size}")
            return

        self.reach_new.setText(str(geo["reach"]))
        self.stack_new.setText(str(geo["stack"]))
        self.chain_new.setText(str(geo["chainstay_len"]))
        self.wheel_new.setText(str(geo["wheelbase"]))
        self.seatl_new.setText(str(geo["seat_tube_len"]))
        self.seata_new.setText(str(geo["seat_tube_angle"]))
        self.htubea_new.setText(str(geo["head_tube_angle"]))
        self.htubel_new.setText(str(geo["head_tube_len"]))

        label = f"{bike_name}  {size}"
        self.bikeName_new.setText(label)

        # Auto-assign next color
        self.color_index = (self.color_index + 1) % len(COLORS)
        self.color_new.setText(COLORS[self.color_index])

        print(f"Loaded: {label}")

    # ---- Update / Draw ----
    def _read_fields(self):
        """Read current values from text fields into self.*."""
        try:
            self.reach = float(self.reach_new.text())
            self.stack = float(self.stack_new.text())
            self.chainstay_len = float(self.chain_new.text())
            self.wheelbase = float(self.wheel_new.text())
            self.seat_tube_len = float(self.seatl_new.text())
            self.seat_tube_angle = float(self.seata_new.text())
            self.head_tube_angle = float(self.htubea_new.text())
            self.head_tube_len = float(self.htubel_new.text())
        except ValueError:
            print("Please enter valid numeric values for geometry.")
            return False

        self.name = self.bikeName_new.text() or "new bike"
        self.color = self.color_new.text() or "k"
        return True

    def draw(self):
        if not self._read_fields():
            return

        print(f"Drawing bike: {self.name}")
        plt.figure("Bike Drawer — Geometry Comparator")
        plt.subplot(111, aspect='equal')

        draw_bike(self.chainstay_len, self.seat_tube_len, self.seat_tube_angle,
                  self.reach, self.stack, self.wheelbase,
                  self.y_rh, self.color, self.name,
                  head_tube_angle=self.head_tube_angle,
                  head_tube_len=self.head_tube_len)
        plt.xlabel("mm")
        plt.ylabel("mm")
        plt.title("Bike Frame Geometry Comparison")
        plt.legend(loc='best')
        plt.grid(True, alpha=0.3)
        plt.show(block=False)
        plt.draw()

    def clear_plot(self):
        print("Cleared plot.")
        plt.figure("Bike Drawer — Geometry Comparator")
        plt.clf()
        plt.draw()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    mainWin = MainWindow()
    mainWin.show()
    sys.exit(app.exec_())

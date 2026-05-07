"""
Database of popular road bike frame geometries.

Each bike model maps to a dict of sizes. Each size contains:
  - seat_tube_len  (mm, centre-to-top)
  - chainstay_len  (mm)
  - wheelbase      (mm)
  - stack          (mm)
  - reach          (mm)
  - seat_tube_angle (degrees)
  - head_tube_angle (degrees)
  - head_tube_len   (mm)
  - top_tube_len    (mm, effective / horizontal)

Sources: manufacturer geometry charts (2024-2025 model years).
Values are approximate and may differ between model years.
"""

BIKE_DATABASE = {
    "Canyon Ultimate CF SL": {
        "2XS (46)": {"seat_tube_len": 440, "chainstay_len": 405, "wheelbase": 968, "stack": 504, "reach": 371, "seat_tube_angle": 74.0, "head_tube_angle": 71.5, "head_tube_len": 105, "top_tube_len": 518},
        "XS (49)":  {"seat_tube_len": 467, "chainstay_len": 405, "wheelbase": 972, "stack": 522, "reach": 376, "seat_tube_angle": 74.0, "head_tube_angle": 72.0, "head_tube_len": 120, "top_tube_len": 525},
        "S (52)":   {"seat_tube_len": 496, "chainstay_len": 405, "wheelbase": 979, "stack": 545, "reach": 383, "seat_tube_angle": 73.5, "head_tube_angle": 72.5, "head_tube_len": 140, "top_tube_len": 538},
        "M (54)":   {"seat_tube_len": 520, "chainstay_len": 405, "wheelbase": 988, "stack": 567, "reach": 391, "seat_tube_angle": 73.5, "head_tube_angle": 73.25,"head_tube_len": 155, "top_tube_len": 549},
        "L (58)":   {"seat_tube_len": 555, "chainstay_len": 405, "wheelbase": 1005,"stack": 600, "reach": 400, "seat_tube_angle": 73.0, "head_tube_angle": 73.5, "head_tube_len": 185, "top_tube_len": 571},
        "XL (61)":  {"seat_tube_len": 585, "chainstay_len": 405, "wheelbase": 1020,"stack": 630, "reach": 408, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 210, "top_tube_len": 587},
    },
    "Canyon Endurace CF SL": {
        "2XS (46)": {"seat_tube_len": 445, "chainstay_len": 415, "wheelbase": 975, "stack": 525, "reach": 363, "seat_tube_angle": 74.0, "head_tube_angle": 71.5, "head_tube_len": 115, "top_tube_len": 515},
        "XS (49)":  {"seat_tube_len": 470, "chainstay_len": 415, "wheelbase": 980, "stack": 545, "reach": 368, "seat_tube_angle": 74.0, "head_tube_angle": 72.0, "head_tube_len": 130, "top_tube_len": 524},
        "S (52)":   {"seat_tube_len": 500, "chainstay_len": 415, "wheelbase": 985, "stack": 568, "reach": 375, "seat_tube_angle": 73.5, "head_tube_angle": 72.5, "head_tube_len": 150, "top_tube_len": 537},
        "M (54)":   {"seat_tube_len": 525, "chainstay_len": 415, "wheelbase": 994, "stack": 590, "reach": 382, "seat_tube_angle": 73.5, "head_tube_angle": 73.0, "head_tube_len": 170, "top_tube_len": 547},
        "L (58)":   {"seat_tube_len": 560, "chainstay_len": 415, "wheelbase": 1013,"stack": 624, "reach": 394, "seat_tube_angle": 73.0, "head_tube_angle": 73.5, "head_tube_len": 200, "top_tube_len": 568},
        "XL (61)":  {"seat_tube_len": 590, "chainstay_len": 415, "wheelbase": 1028,"stack": 654, "reach": 402, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 225, "top_tube_len": 584},
    },
    "Specialized Tarmac SL8": {
        "44":  {"seat_tube_len": 395, "chainstay_len": 410, "wheelbase": 970, "stack": 487, "reach": 363, "seat_tube_angle": 75.0, "head_tube_angle": 71.2, "head_tube_len": 95,  "top_tube_len": 501},
        "49":  {"seat_tube_len": 441, "chainstay_len": 410, "wheelbase": 975, "stack": 515, "reach": 372, "seat_tube_angle": 74.5, "head_tube_angle": 72.0, "head_tube_len": 110, "top_tube_len": 519},
        "52":  {"seat_tube_len": 473, "chainstay_len": 410, "wheelbase": 981, "stack": 537, "reach": 380, "seat_tube_angle": 74.0, "head_tube_angle": 72.5, "head_tube_len": 130, "top_tube_len": 535},
        "54":  {"seat_tube_len": 498, "chainstay_len": 410, "wheelbase": 988, "stack": 556, "reach": 387, "seat_tube_angle": 73.5, "head_tube_angle": 73.0, "head_tube_len": 145, "top_tube_len": 546},
        "56":  {"seat_tube_len": 522, "chainstay_len": 410, "wheelbase": 998, "stack": 578, "reach": 395, "seat_tube_angle": 73.0, "head_tube_angle": 73.25,"head_tube_len": 165, "top_tube_len": 560},
        "58":  {"seat_tube_len": 546, "chainstay_len": 410, "wheelbase": 1010,"stack": 601, "reach": 402, "seat_tube_angle": 73.0, "head_tube_angle": 73.5, "head_tube_len": 185, "top_tube_len": 575},
        "61":  {"seat_tube_len": 575, "chainstay_len": 410, "wheelbase": 1025,"stack": 631, "reach": 410, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 210, "top_tube_len": 592},
    },
    "Trek Madone SLR": {
        "47":  {"seat_tube_len": 425, "chainstay_len": 410, "wheelbase": 972, "stack": 500, "reach": 370, "seat_tube_angle": 75.0, "head_tube_angle": 71.5, "head_tube_len": 98,  "top_tube_len": 505},
        "50":  {"seat_tube_len": 457, "chainstay_len": 410, "wheelbase": 978, "stack": 524, "reach": 376, "seat_tube_angle": 74.5, "head_tube_angle": 72.0, "head_tube_len": 115, "top_tube_len": 522},
        "52":  {"seat_tube_len": 480, "chainstay_len": 410, "wheelbase": 982, "stack": 540, "reach": 382, "seat_tube_angle": 74.0, "head_tube_angle": 72.5, "head_tube_len": 130, "top_tube_len": 536},
        "54":  {"seat_tube_len": 505, "chainstay_len": 410, "wheelbase": 990, "stack": 560, "reach": 390, "seat_tube_angle": 73.5, "head_tube_angle": 73.0, "head_tube_len": 150, "top_tube_len": 550},
        "56":  {"seat_tube_len": 530, "chainstay_len": 410, "wheelbase": 1000,"stack": 583, "reach": 398, "seat_tube_angle": 73.0, "head_tube_angle": 73.25,"head_tube_len": 170, "top_tube_len": 565},
        "58":  {"seat_tube_len": 555, "chainstay_len": 410, "wheelbase": 1012,"stack": 607, "reach": 405, "seat_tube_angle": 73.0, "head_tube_angle": 73.5, "head_tube_len": 190, "top_tube_len": 578},
        "62":  {"seat_tube_len": 590, "chainstay_len": 410, "wheelbase": 1030,"stack": 642, "reach": 415, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 225, "top_tube_len": 600},
    },
    "Pinarello Dogma F": {
        "43":  {"seat_tube_len": 420, "chainstay_len": 408, "wheelbase": 967, "stack": 488, "reach": 368, "seat_tube_angle": 75.5, "head_tube_angle": 71.0, "head_tube_len": 95,  "top_tube_len": 500},
        "46.5":{"seat_tube_len": 448, "chainstay_len": 408, "wheelbase": 973, "stack": 510, "reach": 374, "seat_tube_angle": 75.0, "head_tube_angle": 71.5, "head_tube_len": 108, "top_tube_len": 515},
        "50":  {"seat_tube_len": 480, "chainstay_len": 408, "wheelbase": 978, "stack": 530, "reach": 380, "seat_tube_angle": 74.0, "head_tube_angle": 72.0, "head_tube_len": 125, "top_tube_len": 530},
        "51.5":{"seat_tube_len": 496, "chainstay_len": 408, "wheelbase": 983, "stack": 542, "reach": 384, "seat_tube_angle": 73.5, "head_tube_angle": 72.5, "head_tube_len": 135, "top_tube_len": 539},
        "53":  {"seat_tube_len": 515, "chainstay_len": 408, "wheelbase": 990, "stack": 555, "reach": 390, "seat_tube_angle": 73.5, "head_tube_angle": 73.0, "head_tube_len": 150, "top_tube_len": 550},
        "55":  {"seat_tube_len": 535, "chainstay_len": 408, "wheelbase": 1000,"stack": 575, "reach": 397, "seat_tube_angle": 73.0, "head_tube_angle": 73.25,"head_tube_len": 168, "top_tube_len": 562},
        "56":  {"seat_tube_len": 547, "chainstay_len": 408, "wheelbase": 1008,"stack": 590, "reach": 402, "seat_tube_angle": 73.0, "head_tube_angle": 73.5, "head_tube_len": 180, "top_tube_len": 572},
        "57.5":{"seat_tube_len": 562, "chainstay_len": 408, "wheelbase": 1018,"stack": 607, "reach": 408, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 198, "top_tube_len": 585},
        "60":  {"seat_tube_len": 585, "chainstay_len": 408, "wheelbase": 1030,"stack": 630, "reach": 414, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 220, "top_tube_len": 598},
        "62":  {"seat_tube_len": 605, "chainstay_len": 408, "wheelbase": 1042,"stack": 655, "reach": 420, "seat_tube_angle": 72.0, "head_tube_angle": 73.5, "head_tube_len": 242, "top_tube_len": 612},
    },
    "Cervelo R5": {
        "48":  {"seat_tube_len": 440, "chainstay_len": 407, "wheelbase": 970, "stack": 505, "reach": 370, "seat_tube_angle": 74.5, "head_tube_angle": 71.5, "head_tube_len": 100, "top_tube_len": 510},
        "51":  {"seat_tube_len": 475, "chainstay_len": 407, "wheelbase": 977, "stack": 530, "reach": 378, "seat_tube_angle": 74.0, "head_tube_angle": 72.0, "head_tube_len": 120, "top_tube_len": 528},
        "54":  {"seat_tube_len": 510, "chainstay_len": 407, "wheelbase": 987, "stack": 555, "reach": 386, "seat_tube_angle": 73.5, "head_tube_angle": 73.0, "head_tube_len": 145, "top_tube_len": 545},
        "56":  {"seat_tube_len": 535, "chainstay_len": 407, "wheelbase": 998, "stack": 577, "reach": 394, "seat_tube_angle": 73.0, "head_tube_angle": 73.25,"head_tube_len": 165, "top_tube_len": 560},
        "58":  {"seat_tube_len": 560, "chainstay_len": 407, "wheelbase": 1010,"stack": 602, "reach": 402, "seat_tube_angle": 73.0, "head_tube_angle": 73.5, "head_tube_len": 188, "top_tube_len": 576},
        "61":  {"seat_tube_len": 590, "chainstay_len": 407, "wheelbase": 1025,"stack": 635, "reach": 412, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 218, "top_tube_len": 595},
    },
    "Colnago V4Rs": {
        "42s": {"seat_tube_len": 420, "chainstay_len": 408, "wheelbase": 968, "stack": 493, "reach": 369, "seat_tube_angle": 75.5, "head_tube_angle": 71.0, "head_tube_len": 97,  "top_tube_len": 502},
        "45s": {"seat_tube_len": 448, "chainstay_len": 408, "wheelbase": 973, "stack": 512, "reach": 375, "seat_tube_angle": 75.0, "head_tube_angle": 71.5, "head_tube_len": 110, "top_tube_len": 516},
        "48s": {"seat_tube_len": 476, "chainstay_len": 408, "wheelbase": 978, "stack": 530, "reach": 380, "seat_tube_angle": 74.0, "head_tube_angle": 72.0, "head_tube_len": 125, "top_tube_len": 530},
        "50s": {"seat_tube_len": 497, "chainstay_len": 408, "wheelbase": 985, "stack": 545, "reach": 386, "seat_tube_angle": 73.5, "head_tube_angle": 72.5, "head_tube_len": 140, "top_tube_len": 542},
        "52s": {"seat_tube_len": 517, "chainstay_len": 408, "wheelbase": 992, "stack": 560, "reach": 392, "seat_tube_angle": 73.5, "head_tube_angle": 73.0, "head_tube_len": 155, "top_tube_len": 554},
        "54s": {"seat_tube_len": 540, "chainstay_len": 408, "wheelbase": 1002,"stack": 580, "reach": 398, "seat_tube_angle": 73.0, "head_tube_angle": 73.25,"head_tube_len": 172, "top_tube_len": 566},
        "56s": {"seat_tube_len": 558, "chainstay_len": 408, "wheelbase": 1012,"stack": 598, "reach": 405, "seat_tube_angle": 73.0, "head_tube_angle": 73.5, "head_tube_len": 190, "top_tube_len": 580},
        "58s": {"seat_tube_len": 580, "chainstay_len": 408, "wheelbase": 1024,"stack": 620, "reach": 412, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 212, "top_tube_len": 594},
        "60s": {"seat_tube_len": 600, "chainstay_len": 408, "wheelbase": 1036,"stack": 645, "reach": 419, "seat_tube_angle": 72.0, "head_tube_angle": 73.5, "head_tube_len": 235, "top_tube_len": 608},
    },
    "Giant TCR Advanced SL": {
        "XS (43.5)": {"seat_tube_len": 415, "chainstay_len": 405, "wheelbase": 964, "stack": 498, "reach": 367, "seat_tube_angle": 74.5, "head_tube_angle": 71.0, "head_tube_len": 100, "top_tube_len": 507},
        "S (46.5)":  {"seat_tube_len": 450, "chainstay_len": 405, "wheelbase": 972, "stack": 520, "reach": 374, "seat_tube_angle": 74.0, "head_tube_angle": 72.0, "head_tube_len": 115, "top_tube_len": 523},
        "M (50)":    {"seat_tube_len": 485, "chainstay_len": 405, "wheelbase": 980, "stack": 540, "reach": 382, "seat_tube_angle": 73.5, "head_tube_angle": 72.5, "head_tube_len": 132, "top_tube_len": 538},
        "ML (53.5)": {"seat_tube_len": 518, "chainstay_len": 405, "wheelbase": 990, "stack": 562, "reach": 390, "seat_tube_angle": 73.25,"head_tube_angle": 73.0, "head_tube_len": 152, "top_tube_len": 553},
        "L (55.5)":  {"seat_tube_len": 540, "chainstay_len": 405, "wheelbase": 1000,"stack": 582, "reach": 397, "seat_tube_angle": 73.0, "head_tube_angle": 73.25,"head_tube_len": 170, "top_tube_len": 565},
        "XL (58)":   {"seat_tube_len": 567, "chainstay_len": 405, "wheelbase": 1015,"stack": 610, "reach": 405, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 195, "top_tube_len": 582},
    },
    "Bianchi Oltre RC": {
        "47":  {"seat_tube_len": 441, "chainstay_len": 410, "wheelbase": 972, "stack": 510, "reach": 370, "seat_tube_angle": 74.5, "head_tube_angle": 71.5, "head_tube_len": 105, "top_tube_len": 512},
        "50":  {"seat_tube_len": 473, "chainstay_len": 410, "wheelbase": 978, "stack": 530, "reach": 377, "seat_tube_angle": 74.0, "head_tube_angle": 72.0, "head_tube_len": 122, "top_tube_len": 528},
        "53":  {"seat_tube_len": 505, "chainstay_len": 410, "wheelbase": 988, "stack": 553, "reach": 385, "seat_tube_angle": 73.5, "head_tube_angle": 72.5, "head_tube_len": 142, "top_tube_len": 543},
        "55":  {"seat_tube_len": 530, "chainstay_len": 410, "wheelbase": 997, "stack": 574, "reach": 393, "seat_tube_angle": 73.0, "head_tube_angle": 73.0, "head_tube_len": 160, "top_tube_len": 558},
        "57":  {"seat_tube_len": 555, "chainstay_len": 410, "wheelbase": 1008,"stack": 596, "reach": 400, "seat_tube_angle": 73.0, "head_tube_angle": 73.5, "head_tube_len": 180, "top_tube_len": 572},
        "59":  {"seat_tube_len": 575, "chainstay_len": 410, "wheelbase": 1020,"stack": 620, "reach": 408, "seat_tube_angle": 72.5, "head_tube_angle": 73.5, "head_tube_len": 202, "top_tube_len": 588},
        "61":  {"seat_tube_len": 595, "chainstay_len": 410, "wheelbase": 1032,"stack": 645, "reach": 416, "seat_tube_angle": 72.0, "head_tube_angle": 73.5, "head_tube_len": 225, "top_tube_len": 604},
    },
    "Scott Addict RC": {
        "XXS (47)": {"seat_tube_len": 430, "chainstay_len": 405, "wheelbase": 968, "stack": 505, "reach": 369, "seat_tube_angle": 74.5, "head_tube_angle": 71.5, "head_tube_len": 100, "top_tube_len": 510},
        "XS (49)":  {"seat_tube_len": 460, "chainstay_len": 405, "wheelbase": 974, "stack": 523, "reach": 375, "seat_tube_angle": 74.0, "head_tube_angle": 72.0, "head_tube_len": 115, "top_tube_len": 524},
        "S (52)":   {"seat_tube_len": 490, "chainstay_len": 405, "wheelbase": 982, "stack": 543, "reach": 382, "seat_tube_angle": 73.5, "head_tube_angle": 72.5, "head_tube_len": 135, "top_tube_len": 538},
        "M (54)":   {"seat_tube_len": 515, "chainstay_len": 405, "wheelbase": 990, "stack": 563, "reach": 390, "seat_tube_angle": 73.5, "head_tube_angle": 73.0, "head_tube_len": 155, "top_tube_len": 552},
        "L (56)":   {"seat_tube_len": 540, "chainstay_len": 405, "wheelbase": 1002,"stack": 585, "reach": 398, "seat_tube_angle": 73.0, "head_tube_angle": 73.25,"head_tube_len": 175, "top_tube_len": 567},
        "XL (58)":  {"seat_tube_len": 565, "chainstay_len": 405, "wheelbase": 1015,"stack": 608, "reach": 406, "seat_tube_angle": 73.0, "head_tube_angle": 73.5, "head_tube_len": 195, "top_tube_len": 582},
    },
}


def get_bike_names():
    """Return sorted list of bike model names."""
    return sorted(BIKE_DATABASE.keys())


def get_sizes(bike_name):
    """Return list of available sizes for a given bike model."""
    if bike_name in BIKE_DATABASE:
        return list(BIKE_DATABASE[bike_name].keys())
    return []


def get_geometry(bike_name, size):
    """Return geometry dict for a given bike model and size, or None."""
    return BIKE_DATABASE.get(bike_name, {}).get(size, None)

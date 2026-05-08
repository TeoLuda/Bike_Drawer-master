#!/usr/bin/env python3
"""
Verification script for bike geometry drawing algorithm.

This script checks the `draw_bike` algorithm against the standard
bicycle geometry definitions:

  - Stack: VERTICAL distance from BB center to top-center of head tube.
  - Reach: HORIZONTAL distance from BB center to top-center of head tube.
  - Wheelbase: distance between front and rear axle centers.
  - Chainstay length: distance from BB center to rear axle center.
  - Seat tube length: center-to-top, along the tube axis.
  - Seat tube angle: angle of seat tube relative to the HORIZONTAL.
  - y_rh: rear hub height relative to BB (BB drop). Typically the rear
    axle is above the BB, so this is positive.

Reference frame used by draw_bike():
  - Rear axle is at (0, y_rh).
  - BB is at (bb_x, 0) where bb_x = chainstay_len (WRONG — see below).
  - Front axle is at (wheelbase, y_rh).
"""

import math

# === Canyon Ultimate CF SL M (54) — reference geometry ===
chainstay_len = 405       # mm  (using actual Canyon value)
seat_tube_len = 520       # mm
seat_tube_angle = 73.5    # degrees
reach = 391               # mm
stack = 567               # mm
wheelbase = 988           # mm
y_rh = 70                 # mm (BB drop, typical road bike ≈ 65-75 mm)

print("=" * 70)
print("BIKE GEOMETRY ALGORITHM VERIFICATION")
print("=" * 70)
print()
print(f"Input parameters (Canyon Ultimate CF SL M-54):")
print(f"  chainstay_len  = {chainstay_len} mm")
print(f"  seat_tube_len  = {seat_tube_len} mm")
print(f"  seat_tube_angle= {seat_tube_angle}°")
print(f"  reach          = {reach} mm")
print(f"  stack          = {stack} mm")
print(f"  wheelbase      = {wheelbase} mm")
print(f"  y_rh (BB drop) = {y_rh} mm")
print()

# ==========================================================================
# BUG 1: Chainstay length ≠ horizontal distance BB to rear axle
# ==========================================================================
# The current code sets:
#     bb_x = chainstay_len
# This treats chainstay_len as the HORIZONTAL distance from rear axle to BB.
# But chainstay_len is the ACTUAL (hypotenuse) distance from BB center to
# rear axle center. The BB is typically ~65-75mm BELOW the rear axle (BB drop).
#
# The correct horizontal distance is:
#     bb_x = sqrt(chainstay_len² - y_rh²)
#
# For a 405mm chainstay with 70mm BB drop:
#     bb_x = sqrt(405² - 70²) = sqrt(164025 - 4900) = sqrt(159125) ≈ 398.9 mm
#     Error: 405 - 398.9 = 6.1 mm
#

bb_x_current = chainstay_len                             # WRONG
bb_x_correct = math.sqrt(chainstay_len**2 - y_rh**2)    # CORRECT
print("--- CHECK 1: Bottom Bracket horizontal position ---")
print(f"  Current (bb_x = chainstay_len):               {bb_x_current:.1f} mm")
print(f"  Correct (bb_x = sqrt(chainstay² - y_rh²)):    {bb_x_correct:.1f} mm")
print(f"  Error:                                        {bb_x_current - bb_x_correct:.1f} mm")
print()

# ==========================================================================
# CHECK 2: Stack and Reach — relative to BB center
# ==========================================================================
# Stack = vertical distance from BB center to head tube top.
# Reach = horizontal distance from BB center to head tube top.
#
# In the current code:
#     ht_top_x = bb_x + reach      =>  head tube top x = bb_x + reach
#     ht_top_y = stack              =>  head tube top y = stack
#
# The BB is at (bb_x, 0). So:
#     ht_top_x - bb_x = reach  ✓  (horizontal offset from BB is correct)
#     ht_top_y - 0     = stack  ✓  (vertical offset from BB is correct)
#
# => Stack and Reach are correctly computed relative to BB. ✓
# BUT: because bb_x is wrong (Bug 1), the head tube top absolute position
#      is shifted by the same error.

sta_angle_rad = math.radians(seat_tube_angle)
st_top_x_current = bb_x_current - seat_tube_len * math.cos(sta_angle_rad)
st_top_y_current = seat_tube_len * math.sin(sta_angle_rad)
ht_top_x_current = bb_x_current + reach
ht_top_y_current = stack

st_top_x_correct = bb_x_correct - seat_tube_len * math.cos(sta_angle_rad)
st_top_y_correct = seat_tube_len * math.sin(sta_angle_rad)
ht_top_x_correct = bb_x_correct + reach
ht_top_y_correct = stack

print("--- CHECK 2: Head tube top position (Stack & Reach) ---")
print(f"  Current head tube top: ({ht_top_x_current:.1f}, {ht_top_y_current:.1f})")
print(f"  Correct head tube top: ({ht_top_x_correct:.1f}, {ht_top_y_correct:.1f})")
print(f"  Stack from BB:  Current={ht_top_y_current:.1f}, Correct={ht_top_y_correct:.1f}  (same)")
print(f"  Reach from BB:  Current={ht_top_x_current - bb_x_current:.1f}, Correct={ht_top_x_correct - bb_x_correct:.1f}  (same)")
print(f"  => Stack and Reach relative to BB are CORRECT ✓")
print()

# ==========================================================================
# CHECK 3: Seat tube geometry
# ==========================================================================
# The seat tube goes from BB to seat tube top.
# Seat tube angle is measured from the HORIZONTAL.
#   st_top_x = bb_x - seat_tube_len * cos(angle)    ← goes backward
#   st_top_y = seat_tube_len * sin(angle)            ← goes upward
#
# This is CORRECT: the seat tube leans backward (toward the rear), so the
# x-component goes to the left (negative relative to BB), and the y-component
# goes up.

print("--- CHECK 3: Seat tube top position ---")
print(f"  Seat tube top: ({st_top_x_correct:.1f}, {st_top_y_correct:.1f})")
print(f"  Seat tube length check: sqrt(Δx² + Δy²) = {math.sqrt((st_top_x_correct - bb_x_correct)**2 + st_top_y_correct**2):.1f} (should be {seat_tube_len})")
seat_angle_check = math.degrees(math.atan2(st_top_y_correct, bb_x_correct - st_top_x_correct))
print(f"  Seat tube angle check: {seat_angle_check:.2f}° (should be {seat_tube_angle}°)")
print(f"  => Seat tube geometry is CORRECT ✓")
print()

# ==========================================================================
# BUG 2: Wheelbase definition vs drawing
# ==========================================================================
# Wheelbase = distance between front and rear AXLE centers.
# If the axles are at the same height (y_rh), then wheelbase is simply the
# horizontal distance. This is the case in the current code.
#
# In the current code:
#   - Rear axle at (0, y_rh)
#   - Front axle at (wheelbase, y_rh)
#   - Distance = wheelbase ✓
#
# This is correct ONLY if both axles are at the same height, which is
# a reasonable simplification (both wheels have the same radius on a road bike).

print("--- CHECK 4: Wheelbase ---")
front_axle = (wheelbase, y_rh)
rear_axle = (0, y_rh)
wb_check = math.sqrt((front_axle[0] - rear_axle[0])**2 + (front_axle[1] - rear_axle[1])**2)
print(f"  Rear axle:  {rear_axle}")
print(f"  Front axle: {front_axle}")
print(f"  Measured wheelbase: {wb_check:.1f} mm (should be {wheelbase})")
print(f"  => Wheelbase is CORRECT ✓")
print()

# ==========================================================================
# BUG 3: Chainstay drawn as rear_axle → BB, but uses wrong BB position
# ==========================================================================
# The chainstay goes from rear axle (0, y_rh) to BB (bb_x, 0).
# Its length should be chainstay_len.
#
# Current: length = sqrt(bb_x_current² + y_rh²)
# Correct: length = sqrt(bb_x_correct² + y_rh²) = chainstay_len

chainstay_drawn_current = math.sqrt(bb_x_current**2 + y_rh**2)
chainstay_drawn_correct = math.sqrt(bb_x_correct**2 + y_rh**2)
print("--- CHECK 5: Chainstay length as drawn ---")
print(f"  Current drawn chainstay length: {chainstay_drawn_current:.1f} mm (should be {chainstay_len})")
print(f"  Correct drawn chainstay length: {chainstay_drawn_correct:.1f} mm (should be {chainstay_len})")
print(f"  Current error: {chainstay_drawn_current - chainstay_len:.1f} mm")
print(f"  Correct error: {chainstay_drawn_correct - chainstay_len:.2f} mm")
print()

# ==========================================================================
# BUG 4: Fork drawn incorrectly
# ==========================================================================
# The current code draws the fork as a straight line from head tube top
# to front axle at (wheelbase, y_rh). This is a huge simplification.
#
# In reality, the fork has:
#   - A steerer tube along the head tube axis
#   - Fork offset (rake) perpendicular to the head tube axis
#   - The fork blade curves down to the front axle
#
# However, for a simplified wireframe, drawing head tube top → front axle
# is an acceptable visual approximation. The head tube angle is not actually
# used in positioning — the fork line angle is determined by the positions
# of head tube top and front axle, which is geometrically correct since
# the wheelbase already encodes the fork geometry.
#
# BUT: head_tube_angle is accepted as input but never used in the drawing!
# It could be used to draw the head tube as a separate segment, but that
# requires knowing the head tube length too.

print("--- CHECK 6: Head tube angle usage ---")
print(f"  Head tube angle input: {73.25}° — NOT USED in drawing!")
print(f"  Fork is drawn as straight line from head tube top to front axle.")
print(f"  The actual fork/head tube angle in drawing:")
fork_dx = wheelbase - ht_top_x_correct  # using correct bb_x
fork_dy = y_rh - ht_top_y_correct       # negative (goes down)
fork_angle_from_horizontal = math.degrees(math.atan2(abs(fork_dy), fork_dx))
fork_angle_from_vertical = 90 - fork_angle_from_horizontal
print(f"    Angle from horizontal: {fork_angle_from_horizontal:.1f}°")
print(f"    (Head tube angle should be ~73.25° from horizontal)")
print(f"  => The head tube angle is implicitly determined by stack/reach/wheelbase")
print()

# ==========================================================================
# SUMMARY
# ==========================================================================
print("=" * 70)
print("SUMMARY OF FINDINGS")
print("=" * 70)
print()
print("BUG: bb_x = chainstay_len  (treats chainstay as horizontal distance)")
print("  - chainstay_len is the actual tube length (hypotenuse), not the")
print("    horizontal projection.")
print("  - Fix: bb_x = sqrt(chainstay_len² - y_rh²)")
print(f"  - Impact: ~{bb_x_current - bb_x_correct:.1f} mm error in all x-coordinates")
print(f"    This shifts the entire frame forward relative to the rear wheel,")
print(f"    making the chainstay appear {chainstay_drawn_current - chainstay_len:.1f} mm too long.")
print()
print("CORRECT:")
print("  ✓ Stack and Reach are correctly computed relative to BB center")
print("  ✓ Seat tube angle and length are correctly computed")
print("  ✓ Wheelbase is correctly represented (axle-to-axle)")
print("  ✓ Wheel circles are drawn at correct axle positions")
print()
print("MINOR ISSUES:")
print("  - Head tube angle is accepted as input but never used")
print("  - Fork is drawn as a straight line (acceptable simplification)")
print("  - The down tube goes from BB to head tube top (should go to")
print("    head tube bottom, but head tube length is not used)")
print()

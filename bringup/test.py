import rp2
import time

from ttboard.boot.demoboard_detect import DemoboardDetect
DemoboardDetect.probe()

from ttboard.demoboard import DemoBoard
from ttboard.mode import RPMode

tt = DemoBoard()
tt.mode = RPMode.ASIC_MANUAL_INPUTS

tt.shuttle.tt_um_htfab_split_flops.enable()

@rp2.asm_pio(set_init=rp2.PIO.OUT_LOW, sideset_init=rp2.PIO.OUT_LOW)
def nonoverlapping_clocks():
    wrap_target()
    set(pins, 0).side(0)
    set(pins, 1).side(0)
    set(pins, 0).side(0)
    set(pins, 0).side(1)
    wrap()

sm = rp2.StateMachine(0, nonoverlapping_clocks, freq=200000, set_base=tt.pins.pin_rp_projclk, sideset_base=tt.pins.pin_ui_in5)
sm.active(1)

time.sleep(0.1)
tt.reset_project(1)
time.sleep(0.1)
tt.reset_project(0)


"""Keikyu section. Separate Outliner branches keep each site, vehicle, facade,
plant and service system available for editing after archival reopen."""
from form import *
import westgate,keikyu,roadhardware,afterrain,crossing,utility,skyline,terrace,parked,canopy,fleet
def build():
 with group('01  北品川駅　上り・下り'):
  keikyu.main_platforms()
  keikyu.stairhall()
  westgate.build()
 with group('02  本線　軌道・主回路'):
  keikyu.railway()
  keikyu.wirebanks()
 with group('03  踏切　信号・防止柵'):
  crossing.mastpair()
  crossing.crossroad()
  crossing.controls()
  rain=afterrain.guard()
 with group('04  駅前　舗装・地中の端部'):
  roadhardware.surrounds()
  roadhardware.stationroad()
  roadhardware.school_zone()
 with group('05  路地　近隣街区'):
  terrace.blocks()
  skyline.keikyu()
  parked.shinagawa()
  utility.shinagawa()
  canopy.greenstreet()
 with group('06  京急線列車'):
  trains=fleet.place('K')
 return trains,rain

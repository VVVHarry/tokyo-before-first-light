"""Sash and accessible area lettering. No figures or likenesses."""
from paper import *
def build():
 for name in ('maruOpen','maruZone','maruSocket'):
  assert not (dest/(name+'.png')).exists()
 a=Sheet(270,312,None)
 a.rect(32,19,206,207,'#636765')
 a.text(135,86,'開',98,6,white)
 a.rect(128,149,14,27,white)
 a.d.polygon([(97,174),(173,174),(135,207)],fill=white)
 a.text(135,274,'OPEN',62,'b','#565956')
 a.save('maruOpen')
 a=Sheet(621,218,'#184688')
 a.rect(6,6,609,206,white)
 a.rect(10,10,601,198,'#184688')
 a.text(311,72,'フリースペース',72,6,white,spacing=2)
 a.text(310,157,'MULTI-PURPOSE AREA',39,'b',white,spacing=1)
 a.save('maruZone')
 a=Sheet(682,121,'#292d32')
 a.text(341,39,'充電用コンセント',43,6,white)
 a.text(341,89,'AC 100 V',29,'b',white)
 a.save('maruSocket')
if __name__=='__main__':build()
